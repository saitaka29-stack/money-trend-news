// ============================================================
// ★★★ ここに3つ入れてください（' ' の間に貼り付け）★★★
// ============================================================
const CONFIG = {
  LINE_CHANNEL_ACCESS_TOKEN: 'ここにLINEのチャネルアクセストークンを貼る',
  SUBSCRIBERS_TOKEN: 'ここに自分で決めた合言葉を書く',
  MAX_SUBSCRIBERS: '40',
  NOTIFY_EMAIL: '',  // 空のままでOK（このGoogleアカウントに通知が届きます）
  GEMINI_API_KEY: '',  // ← GeminiのAPIキーを ' ' の間に貼る（GitHubに登録できない場合の代わり）
};
// ============================================================
// ↓ここから下は触らなくてOKです（更新のときは、この行から最後までを貼り替え）
// ============================================================

/**
 * 週刊ビジネスニュース：友だち名簿と定員管理（Google Apps Script・無料）
 *
 * 役割
 *  1. LINEの Webhook を受け取り、友だち追加（follow）／ブロック（unfollow）を名簿シートに記録する
 *  2. 先着 MAX_SUBSCRIBERS 人（既定40人）だけを「配信対象（active）」にし、それ以降は「順番待ち（waitlist）」にする
 *     → 順番待ちの人には配信しない（＝LINEの無料枠を超えない）
 *  3. 定員に達したとき・順番待ちが出たとき・空きが出たときに、運営者へメールで通知する
 *  4. GitHub Actions から「配信対象の userId 一覧」を取り出せるようにする（合言葉つき）
 *  5. 「今週」と送られたら、今週号（月曜に配信したもの）を返信する（返信なので無料）
 *
 * 設定は、このファイル一番上の CONFIG（1〜10行目）に書く（または「プロジェクトの設定 → スクリプト プロパティ」でも可）
 *  LINE_CHANNEL_ACCESS_TOKEN … LINEのチャネルアクセストークン（長期）
 *  SUBSCRIBERS_TOKEN         … GitHub Actions と共有する合言葉（自分で決めた長い文字列）
 *  MAX_SUBSCRIBERS           … 定員（省略時 40）
 *  NOTIFY_EMAIL              … 通知先メール（省略時はこのスクリプトの所有者）
 *
 * ※ 返信（reply）メッセージはLINEの通数に数えられないので、何人に返信しても無料。
 */

const SHEET_NAME = '名簿';
const ISSUE_SHEET = '今週号'; // 月曜の配信後に GitHub Actions が書き込む（興味の組み合わせ → メッセージ）
const HEADER = ['順番', 'userId', '名前', '登録日時', '状態', '更新日時', '年代', '性別', '興味'];
const COL = { order: 1, userId: 2, name: 3, followedAt: 4, status: 5, updatedAt: 6, age: 7, gender: 8, interests: 9 };

// ---- アンケート（友だち追加したときに、LINEのボタンで答えてもらう。返信は無料）----
const AGES = ['10代', '20代', '30代', '40代', '50代', '60代以上'];
const GENDERS = ['男性', '女性', '回答しない'];
const THEMES = ['新ビジネス・起業', '副業・稼ぎ方', '投資・資産運用', '家計・制度・税金',
  'テクノロジー・AI', '不動産・地域・観光', '消費・流行', '経済・企業動向'];
const MAX_INTERESTS = 3;

function prop_(key, fallback) {
  const v = PropertiesService.getScriptProperties().getProperty(key);
  if (v !== null && v !== '') return v;
  const c = typeof CONFIG === 'undefined' ? undefined : CONFIG[key]; // 設定.gs が無くても止まらない
  return c === undefined || c === '' || String(c).indexOf('ここに') === 0 ? fallback : String(c).trim();
}
function newsletterName_() { return prop_('NEWSLETTER_NAME', '今週のビジネスニュース'); }
function maxSubscribers_() { return parseInt(prop_('MAX_SUBSCRIBERS', '40'), 10); }
function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function sheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(SHEET_NAME);
  if (!sh) {
    sh = ss.insertSheet(SHEET_NAME);
    sh.appendRow(HEADER);
    sh.setFrozenRows(1);
  } else if (sh.getRange(1, HEADER.length, 1, 1).getValues()[0][0] !== HEADER[HEADER.length - 1]) {
    sh.getRange(1, 1, 1, HEADER.length).setValues([HEADER]); // 古い名簿に「年代・性別・興味」の列を足す
  }
  return sh;
}

function rows_() {
  const sh = sheet_();
  const last = sh.getLastRow();
  if (last < 2) return [];
  return sh.getRange(2, 1, last - 1, HEADER.length).getValues().map((r, i) => ({
    row: i + 2, order: r[0], userId: r[1], name: r[2], followedAt: r[3], status: r[4],
    age: r[6] || '', gender: r[7] || '', interests: String(r[8] || '').split(',').filter(String),
  }));
}

/** LINE の Webhook（友だち追加・ブロック）と、GitHub Actions からの通知依頼を受け取る */
function doPost(e) {
  const body = JSON.parse((e && e.postData && e.postData.contents) || '{}');

  // GitHub Actions からの通知依頼
  if (body.type === 'notify') {
    if (body.token !== prop_('SUBSCRIBERS_TOKEN', '')) return json_({ error: 'unauthorized' });
    notify_('配信のお知らせ', String(body.message || ''));
    return json_({ ok: true });
  }

  // GitHub Actions からの「今週号」の保存（「今週」と送られたときの返信に使う）
  if (body.type === 'latest') {
    if (body.token !== prop_('SUBSCRIBERS_TOKEN', '')) return json_({ error: 'unauthorized' });
    saveIssues_(body.issues || {});
    return json_({ ok: true, saved: Object.keys(body.issues || {}).length });
  }

  const lock = LockService.getScriptLock();
  lock.waitLock(30000); // 同時に友だち追加が来ても順番が狂わないように
  try {
    (body.events || []).forEach(handleEvent_);
  } finally {
    lock.releaseLock();
  }
  return json_({ ok: true });
}

/** GitHub Actions 用：配信対象（active）の userId を登録順で返す */
function doGet(e) {
  const token = e && e.parameter && e.parameter.token;
  if (!token || token !== prop_('SUBSCRIBERS_TOKEN', '')) return json_({ error: 'unauthorized' });
  const active = rows_().filter(r => r.status === 'active').sort((a, b) => a.order - b.order)
    .map(r => ({ id: r.userId, interests: r.interests }));
  const waitlist = rows_().filter(r => r.status === 'waitlist').length;
  const res = { active: active, waitlist: waitlist, max: maxSubscribers_() };
  if (e.parameter.want === 'gemini') res.gemini_api_key = prop_('GEMINI_API_KEY', '');
  return json_(res);
}

function handleEvent_(ev) {
  const userId = ev.source && ev.source.userId;
  if (!userId) return;
  if (ev.type === 'follow') onFollow_(userId, ev.replyToken);
  if (ev.type === 'unfollow') onUnfollow_(userId);
  if (ev.type === 'postback') onAnswer_(userId, ev.replyToken, ev.postback && ev.postback.data);
  if (ev.type === 'message' && ev.message && ev.message.type === 'text' &&
      /今週|最新号|最新のニュース|バックナンバー/.test(ev.message.text)) {
    let me = rows_().find(r => r.userId === userId);
    if (!me) { onFollow_(userId, null); me = rows_().find(r => r.userId === userId); } // 昔からの友だちも名簿に登録
    const issue = latestFor_(me ? me.interests : []);
    replyMessages_(ev.replyToken, issue || [{ type: 'text', text: 'まだ今週号がありません🙏\n毎週月曜の朝7:30に届きます。届いたあとなら「今週」と送るといつでも読めます。' }]);
    return;
  }
  if (ev.type === 'message' && ev.message && ev.message.type === 'text' &&
      /設定|アンケート|興味|カスタマイズ/.test(ev.message.text)) {
    if (!rows_().find(r => r.userId === userId)) onFollow_(userId, null); // 名簿にいない人（昔からの友だち）も登録
    replyMessages_(ev.replyToken, [{ type: 'text', text: '好みに合わせてニュースを選ぶための質問です（3問・10秒）📝' }, ageQuestion_()]);
  }
}

// ---- アンケート ----
function quick_(text, items) {
  return {
    type: 'text', text: text,
    quickReply: { items: items.slice(0, 13).map(it => ({
      type: 'action',
      action: { type: 'postback', label: it.label.slice(0, 20), data: it.data, displayText: it.label },
    })) },
  };
}
function ageQuestion_() {
  return quick_('Q1. 年代を教えてください', AGES.map(v => ({ label: v, data: 'q=age&v=' + v })));
}
function genderQuestion_() {
  return quick_('Q2. 性別を教えてください', GENDERS.map(v => ({ label: v, data: 'q=gender&v=' + v })));
}
function interestQuestion_(chosen) {
  const left = MAX_INTERESTS - chosen.length;
  const text = chosen.length === 0
    ? `Q3. 興味のある分野を選んでください（${MAX_INTERESTS}つまで）\n選んだ分野のニュースを優先してお届けします📰`
    : `✓ ${chosen.join('、')}\nほかにもあれば選んでください（あと${left}つ）`;
  const items = THEMES.filter(t => chosen.indexOf(t) === -1).map(t => ({ label: t, data: 'q=int&v=' + t }));
  if (chosen.length > 0) items.unshift({ label: 'これで完了', data: 'q=done' });
  return quick_(text, items);
}
function parse_(data) {
  const o = {};
  String(data || '').split('&').forEach(kv => { const i = kv.indexOf('='); if (i > 0) o[kv.slice(0, i)] = kv.slice(i + 1); });
  return o;
}

function onAnswer_(userId, replyToken, data) {
  let me = rows_().find(r => r.userId === userId);
  if (!me) { onFollow_(userId, null); me = rows_().find(r => r.userId === userId); }
  if (!me) return;
  const sh = sheet_();
  const a = parse_(data);
  if (a.q === 'age' && AGES.indexOf(a.v) !== -1) {
    sh.getRange(me.row, COL.age).setValue(a.v);
    sh.getRange(me.row, COL.interests).setValue(''); // 答え直しのときは興味も選び直し
    replyMessages_(replyToken, [genderQuestion_()]);
  } else if (a.q === 'gender' && GENDERS.indexOf(a.v) !== -1) {
    sh.getRange(me.row, COL.gender).setValue(a.v);
    replyMessages_(replyToken, [interestQuestion_([])]);
  } else if (a.q === 'int' && THEMES.indexOf(a.v) !== -1) {
    const chosen = me.interests.filter(t => THEMES.indexOf(t) !== -1);
    if (chosen.indexOf(a.v) === -1 && chosen.length < MAX_INTERESTS) chosen.push(a.v);
    sh.getRange(me.row, COL.interests).setValue(chosen.join(','));
    replyMessages_(replyToken, chosen.length >= MAX_INTERESTS ? finish_(chosen) : [interestQuestion_(chosen)]);
  } else if (a.q === 'done') {
    replyMessages_(replyToken, finish_(me.interests));
  }
  sh.getRange(me.row, COL.updatedAt).setValue(new Date());
}
function doneMessage_(chosen) {
  return { type: 'text', text: `設定ありがとうございます🙌\n「${chosen.join('」「')}」のニュースを優先してお届けします。\n\n・「今週」と送ると、今週号がいつでも読めます\n・好みを変えたいときは「設定」と送ってください` };
}
/** アンケートが終わったら、お礼と一緒に今週号もすぐ届ける（返信なので無料） */
function finish_(chosen) {
  const issue = latestFor_(chosen);
  return issue ? [doneMessage_(chosen), { type: 'text', text: 'さっそく、あなた向けの今週号です👇' }].concat(issue).slice(0, 5)
               : [doneMessage_(chosen)];
}

// ---- 今週号（「今週」と送られたときの返信用）----
function issueSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  return ss.getSheetByName(ISSUE_SHEET) || ss.insertSheet(ISSUE_SHEET);
}
function saveIssues_(issues) {
  const sh = issueSheet_();
  sh.clear();
  const now = new Date();
  const rows = [['興味の組み合わせ', 'メッセージ(JSON)', '保存日時']].concat(
    Object.keys(issues).map(k => [k || '（標準）', JSON.stringify(issues[k]), now]));
  sh.getRange(1, 1, rows.length, 3).setValues(rows);
}
/** その人の興味に一番近い今週号を返す（完全一致 → 重なりが多いもの → 標準）。無ければ null */
function latestFor_(interests) {
  const sh = issueSheet_();
  if (sh.getLastRow() < 2) return null;
  const want = (interests || []).filter(String);
  let best = null, bestScore = -1;
  sh.getRange(2, 1, sh.getLastRow() - 1, 2).getValues().forEach(r => {
    const key = String(r[0]) === '（標準）' ? [] : String(r[0]).split(',').filter(String);
    const overlap = key.filter(t => want.indexOf(t) !== -1).length;
    const exact = key.length === want.length && overlap === want.length;
    const score = exact ? 1000 : (key.length === 0 ? 0.5 : (overlap ? overlap * 10 - key.length : -1));
    if (score > bestScore) { bestScore = score; best = r[1]; }
  });
  try { return best ? JSON.parse(best) : null; } catch (e) { return null; }
}

function onFollow_(userId, replyToken) {
  // 本当にこのLINE公式アカウントの友だちかを確認（偽のリクエスト対策）
  const profile = lineGet_('/v2/bot/profile/' + encodeURIComponent(userId));
  if (!profile) return;

  const sh = sheet_();
  const rows = rows_();
  const max = maxSubscribers_();
  const activeCount = rows.filter(r => r.status === 'active').length;
  const status = activeCount < max ? 'active' : 'waitlist';
  const now = new Date();
  const existing = rows.find(r => r.userId === userId);
  let order;
  if (existing) {
    // ブロック解除などの再登録：並び順は最後尾にする
    order = Math.max(0, ...rows.map(r => Number(r.order) || 0)) + 1;
    sh.getRange(existing.row, 1, 1, HEADER.length).setValues([[order, userId, profile.displayName || '', now, status, now, '', '', '']]);
  } else {
    order = rows.length + 1;
    sh.appendRow([order, userId, profile.displayName || '', now, status, now, '', '', '']);
  }

  if (status === 'active') {
    replyMessages_(replyToken, [
      { type: 'text', text: `友だち追加ありがとうございます！\n毎週月曜の朝7時ごろに「${newsletterName_()}」をお届けします📰\n（今週号は、アンケートのあとすぐ読めます）\n\nあなたに合うニュースを選ぶため、3つだけ質問させてください（10秒で終わります）` },
      ageQuestion_(),
    ]);
    if (activeCount + 1 === max) {
      notify_('定員に達しました', `配信対象が定員の${max}人に達しました。\nこれ以降に友だち追加した人は「順番待ち」になり、配信されません（無料枠を超えないため）。`);
    }
  } else {
    const waitCount = rows.filter(r => r.status === 'waitlist').length + (existing && existing.status === 'waitlist' ? 0 : 1);
    replyMessages_(replyToken, [
      { type: 'text', text: `友だち追加ありがとうございます！\nただいま配信の定員（${max}名）に達しているため、順番待ちとして登録しました。\n空きが出しだい、順番に配信を始めます🙏\n\n配信が始まったときのために、3つだけ質問させてください` },
      ageQuestion_(),
    ]);
    notify_('順番待ちが出ました',
      `${profile.displayName || '（名前なし）'} さんが友だち追加しましたが、定員${max}人を超えているため配信していません。\n現在の順番待ち：${waitCount}人`);
  }
}

function onUnfollow_(userId) {
  const sh = sheet_();
  const rows = rows_();
  const me = rows.find(r => r.userId === userId);
  if (!me || me.status === 'unfollowed') return;
  const wasActive = me.status === 'active';
  sh.getRange(me.row, COL.status, 1, 2).setValues([['unfollowed', new Date()]]);

  if (wasActive) {
    // 空いた枠を、順番待ちの先頭の人に回す
    const next = rows.filter(r => r.status === 'waitlist').sort((a, b) => a.order - b.order)[0];
    if (next) {
      sh.getRange(next.row, COL.status, 1, 2).setValues([['active', new Date()]]);
      notify_('空きが出ました', `ブロックで1枠空いたため、順番待ちの ${next.name || '（名前なし）'} さんを配信対象にしました。次回の配信から届きます。`);
    }
  }
}

function lineGet_(path) {
  const res = UrlFetchApp.fetch('https://api.line.me' + path, {
    headers: { Authorization: 'Bearer ' + prop_('LINE_CHANNEL_ACCESS_TOKEN', '') },
    muteHttpExceptions: true,
  });
  return res.getResponseCode() === 200 ? JSON.parse(res.getContentText()) : null;
}

function replyMessages_(replyToken, messages) {
  if (!replyToken) return;
  UrlFetchApp.fetch('https://api.line.me/v2/bot/message/reply', {
    method: 'post',
    contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + prop_('LINE_CHANNEL_ACCESS_TOKEN', '') },
    payload: JSON.stringify({ replyToken: replyToken, messages: messages.slice(0, 5) }),
    muteHttpExceptions: true,
  });
}

function notify_(subject, message) {
  const to = prop_('NOTIFY_EMAIL', Session.getEffectiveUser().getEmail());
  MailApp.sendEmail(to, '【' + newsletterName_() + '】' + subject, message);
}

/** 動作確認用：エディタでこの関数を実行すると、名簿シート作成と通知メールのテストができる */
// ---- 毎週月曜7時ごろに、GitHub の配信を起動する（GitHub の定期実行は数時間遅れることがあるため）----
// 準備：GitHub のトークンを「プロジェクトの設定 → スクリプト プロパティ」に GITHUB_TOKEN として登録し、
//       setupWeeklyTrigger を1回だけ実行する
function dispatchWeekly() {
  const token = prop_('GITHUB_TOKEN', '');
  const repo = prop_('GITHUB_REPO', 'saitaka29-stack/money-trend-news');
  if (!token) { notify_('配信を起動できませんでした', 'スクリプト プロパティに GITHUB_TOKEN がありません。'); return; }
  const res = UrlFetchApp.fetch(`https://api.github.com/repos/${repo}/actions/workflows/weekly.yml/dispatches`, {
    method: 'post',
    contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json' },
    payload: JSON.stringify({ ref: 'main', inputs: { dry_run: 'false', mode: 'auto' } }),
    muteHttpExceptions: true,
  });
  const code = res.getResponseCode();
  if (code !== 204) {
    notify_('配信を起動できませんでした',
      `GitHub への起動依頼が失敗しました（${code}）。\n${res.getContentText().slice(0, 300)}\n\n` +
      'トークンの期限切れ・権限不足の可能性があります。予備として GitHub の定期実行が遅れて動きます。');
  }
  return code;
}
/** 1回だけ実行：毎週月曜 7:00 ごろ（前後15分）に dispatchWeekly が動くように予約する */
function setupWeeklyTrigger() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'dispatchWeekly')
    .forEach(t => ScriptApp.deleteTrigger(t)); // 何回実行しても予約は1つだけ
  ScriptApp.newTrigger('dispatchWeekly').timeBased().onWeekDay(ScriptApp.WeekDay.MONDAY)
    .atHour(7).nearMinute(0).inTimezone('Asia/Tokyo').create();
  Logger.log('予約しました：毎週月曜 7:00 ごろ（前後15分）');
}

function setupAndTest() {
  sheet_();
  notify_('テスト通知', 'この通知が届けば、メール通知の設定はOKです。');
}
