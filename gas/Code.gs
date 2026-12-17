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
// ↓ここから下は触らなくてOKです
// ============================================================

/**
 * 週刊お金・トレンド新聞：友だち名簿と定員管理（Google Apps Script・無料）
 *
 * 役割
 *  1. LINEの Webhook を受け取り、友だち追加（follow）／ブロック（unfollow）を名簿シートに記録する
 *  2. 先着 MAX_SUBSCRIBERS 人（既定40人）だけを「配信対象（active）」にし、それ以降は「順番待ち（waitlist）」にする
 *     → 順番待ちの人には配信しない（＝LINEの無料枠を超えない）
 *  3. 定員に達したとき・順番待ちが出たとき・空きが出たときに、運営者へメールで通知する
 *  4. GitHub Actions から「配信対象の userId 一覧」を取り出せるようにする（合言葉つき）
 *
 * 設定は、このファイル一番上の CONFIG に書く（または「プロジェクトの設定 → スクリプト プロパティ」でも可）
 *  LINE_CHANNEL_ACCESS_TOKEN … LINEのチャネルアクセストークン（長期）
 *  SUBSCRIBERS_TOKEN         … GitHub Actions と共有する合言葉（自分で決めた長い文字列）
 *  MAX_SUBSCRIBERS           … 定員（省略時 40）
 *  NOTIFY_EMAIL              … 通知先メール（省略時はこのスクリプトの所有者）
 *
 * ※ 返信（reply）メッセージはLINEの通数に数えられないので、何人に返信しても無料。
 */

const SHEET_NAME = '名簿';
const HEADER = ['順番', 'userId', '名前', '登録日時', '状態', '更新日時'];
const COL = { order: 1, userId: 2, name: 3, followedAt: 4, status: 5, updatedAt: 6 };

function prop_(key, fallback) {
  const v = PropertiesService.getScriptProperties().getProperty(key);
  if (v !== null && v !== '') return v;
  const c = CONFIG[key];
  return c === undefined || c === '' || String(c).indexOf('ここに') === 0 ? fallback : String(c).trim();
}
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
  }
  return sh;
}

function rows_() {
  const sh = sheet_();
  const last = sh.getLastRow();
  if (last < 2) return [];
  return sh.getRange(2, 1, last - 1, HEADER.length).getValues().map((r, i) => ({
    row: i + 2, order: r[0], userId: r[1], name: r[2], followedAt: r[3], status: r[4],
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
  const active = rows_().filter(r => r.status === 'active').sort((a, b) => a.order - b.order).map(r => r.userId);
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
    sh.getRange(existing.row, 1, 1, HEADER.length).setValues([[order, userId, profile.displayName || '', now, status, now]]);
  } else {
    order = rows.length + 1;
    sh.appendRow([order, userId, profile.displayName || '', now, status, now]);
  }

  if (status === 'active') {
    reply_(replyToken, '友だち追加ありがとうございます！\n毎週月曜の朝7:30に「読まなくていい週刊 お金・トレンド新聞」をお届けします📰');
    if (activeCount + 1 === max) {
      notify_('定員に達しました', `配信対象が定員の${max}人に達しました。\nこれ以降に友だち追加した人は「順番待ち」になり、配信されません（無料枠を超えないため）。`);
    }
  } else {
    const waitCount = rows.filter(r => r.status === 'waitlist').length + (existing && existing.status === 'waitlist' ? 0 : 1);
    reply_(replyToken, `友だち追加ありがとうございます！\nただいま配信の定員（${max}名）に達しているため、順番待ちとして登録しました。\n空きが出しだい、順番に配信を始めます🙏`);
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

function reply_(replyToken, text) {
  if (!replyToken) return;
  UrlFetchApp.fetch('https://api.line.me/v2/bot/message/reply', {
    method: 'post',
    contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + prop_('LINE_CHANNEL_ACCESS_TOKEN', '') },
    payload: JSON.stringify({ replyToken: replyToken, messages: [{ type: 'text', text: text }] }),
    muteHttpExceptions: true,
  });
}

function notify_(subject, message) {
  const to = prop_('NOTIFY_EMAIL', Session.getEffectiveUser().getEmail());
  MailApp.sendEmail(to, '【お金・トレンド新聞】' + subject, message);
}

/** 動作確認用：エディタでこの関数を実行すると、名簿シート作成と通知メールのテストができる */
function setupAndTest() {
  sheet_();
  notify_('テスト通知', 'この通知が届けば、メール通知の設定はOKです。');
}
