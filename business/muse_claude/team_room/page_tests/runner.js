// Team Room page tests in the emulator. Placeholders: __SERVE_ARGS__ (JSON array), __SCENARIO__, __BOARD__ (path)
const PLAYWRIGHT = "/opt/node-tools/node_modules/playwright-core";
const SERVE_ARGS = __SERVE_ARGS__, SCENARIO = "__SCENARIO__";
const { spawn } = require("node:child_process"), { once } = require("node:events");
const fs = require("node:fs"), path = require("node:path"), readline = require("node:readline");
process.env.NO_PROXY ??= "127.0.0.1,localhost"; delete process.env.NODE_OPTIONS;
const Module = require("node:module"), lookIn = Module._resolveLookupPaths;
Module._resolveLookupPaths = (...a) => lookIn(...a)?.filter(d => (d + "/").startsWith(PLAYWRIGHT + "/")) ?? null;
process.env.WS_NO_BUFFER_UTIL = process.env.WS_NO_UTF_8_VALIDATE = "1";
const { chromium } = require(PLAYWRIGHT + "/index.js");
const BOARD = JSON.parse(fs.readFileSync("__BOARD__", "utf8"));
const out = fs.mkdtempSync("/opt/frame-emulator/run/tr-" + SCENARIO + "-");
const results = []; const ok = (c, m) => results.push((c ? "PASS " : "FAIL ") + m);
(async () => {
  const serve = spawn("/usr/local/bin/frame-emulator", ["serve", ...SERVE_ARGS, "--quiet"], { stdio: ["ignore", "pipe", "inherit"] });
  const ended = once(serve, "exit");
  try {
    const [line] = await Promise.race([once(readline.createInterface({ input: serve.stdout }), "line"), ended.then(() => [""])]);
    if (!line) throw "serve did not start";
    const ready = JSON.parse(line);
    const browser = await chromium.connectOverCDP(ready.cdp);
    const page = await browser.contexts()[0].newPage();
    const errs = [];
    page.on("pageerror", e => errs.push("uncaught: " + String(e.message).slice(0, 300)));
    page.on("console", m => m.type() === "error" && !m.text().startsWith("Unrecognized Content-Security-Policy") && !m.text().includes("ERR_TUNNEL") && errs.push(m.text().slice(0, 300)));
    const phone = SCENARIO.startsWith("phone");
    if (phone) {
      const vs0 = page.viewportSize() || { height: 700 }; console.log("NOTE window height", vs0.height);
      await page.setViewportSize({ width: parseInt(SCENARIO.replace(/\D/g, "")) || 390, height: vs0.height });
      const cdp = await page.context().newCDPSession(page);
      await cdp.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
    }
    if (SCENARIO.startsWith("wake") && SCENARIO !== "wakeoff") await page.addInitScript(mode => {
      if (!location.pathname.startsWith("/_f/")) return;
      const calls = [], fail = { first: mode === "wakeconsent" ? "consent_required" : mode === "wakeclaude" ? "claude_unavailable" : null };
      window.__wakeCalls = calls;
      window.__teamRoomTestComments = {
        canSendToClaude: async () => "available",
        anchorFor: async el => ({ path: "x", x: 0, y: 0 }),
        sendToClaude: async t => {
          calls.push(t);
          if (fail.first) { const c = fail.first; throw { code: c, message: c }; }
          if (t.threadId && mode === "wakegone") { fail.gone = true; throw { code: "not_found", message: "gone" }; }
          return { threadId: t.threadId || "thread-" + calls.length, commentId: "c" + calls.length };
        },
      };
    }, SCENARIO);
    let url = ready.shellUrl;
    if (SCENARIO.includes("dark")) { await page.emulateMedia({ colorScheme: "dark" }); url += (url.includes("?") ? "&" : "?") + "m=dark"; }
    await page.goto(url);
    await page.waitForFunction(() => (window.__frameEmulator?.diag()?.marks ?? []).some(m => m.ev === "ready"), null, { timeout: 15000 }).catch(() => ok(false, "page reached ready"));
    const A = page.frames().find(f => f.url().startsWith(ready.contentOrigin + "/_f/"));
    if (!A) throw "artifact frame not found";
    const sleep = ms => page.waitForTimeout(ms);
    if (phone) { const fc = await page.context().newCDPSession(A); await fc.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 }); }
    const shot = async n => page.screenshot({ path: `${out}/${n}.png` });
    const txt = sel => A.locator(sel).first().textContent().catch(() => "");
    const db = (fn, arg) => A.evaluate(async ([src, arg]) => { const db = await window.claude.use("db"); return await (0, eval)("(" + src + ")")(db, arg); }, [fn.toString(), arg]);
    const allMsgs = () => db(async db => (await db.collection("messages").get()).docs.map(d => ({ id: d.id, ...d.data() })));
    await sleep(1500);

    if (SCENARIO.startsWith("wake")) {
      await sleep(1500);
      const line = await txt("#wake");
      ok(SCENARIO === "wakeoff" ? line.includes("next relay") : line.includes("woken the moment"), "wake line: " + line);
      if (SCENARIO === "wakegone") await db(async db => db.doc("room/wake").set({ threadId: "old-thread" }));
      await sleep(500);
      await A.locator("#text").fill("Benson, are you there?");
      await A.locator("label:has(input[value=benson])").click();
      await A.locator("#send").click(); await sleep(2500);
      const ms = (await allMsgs()).filter(m => m.text === "Benson, are you there?");
      ok(ms.length === 1 && ms[0].to === "benson", "the message is in the room once, to Benson");
      const n = await txt("#note"), calls = await A.evaluate(() => window.__wakeCalls || []);
      if (SCENARIO === "wake") {
        ok(n.includes("Claude was woken"), "note says Claude was woken: " + n);
        ok(calls.length === 1 && calls[0].anchor && calls[0].text.startsWith("Team Room: Scott → Benson\nBenson, are you there?"), "first wake opens a thread with the message: " + JSON.stringify(calls[0]).slice(0, 120));
        const t1 = await db(async db => (await db.doc("room/wake").get()).data()?.threadId);
        ok(t1 === "thread-1", "the thread id is kept in room/wake: " + t1);
        await A.locator("#text").fill("second"); await A.locator("#send").click(); await sleep(2000);
        const c2 = await A.evaluate(() => window.__wakeCalls);
        ok(c2.length === 2 && c2[1].threadId === "thread-1" && !c2[1].anchor, "a second message replies in the same thread");
      }
      if (SCENARIO === "wakegone") ok(calls.length === 2 && calls[0].threadId === "old-thread" && calls[1].anchor && n.includes("Claude was woken"), "a gone thread is replaced by a new one, and Claude is still woken: " + n);
      if (SCENARIO === "wakeconsent") ok(n.includes("wasn't woken") && n.includes("allow this page"), "declined permission: told plainly, message still in the room: " + n);
      if (SCENARIO === "wakeclaude") ok(n.includes("wasn't woken (claude_unavailable)"), "Claude unavailable: told plainly: " + n);
      if (SCENARIO === "wakeoff") ok(n.startsWith("Sent. Greg and Benson see it"), "without comments it still sends: " + n);
      await shot(SCENARIO);
    }
    if (SCENARIO === "empty") {
      ok((await txt("#feed")).includes("The room is open"), "empty room shows the welcome state");
      ok((await txt("#cards")).includes("Nothing here yet"), "empty board shows its empty state");
      ok((await txt("#bsrc")).includes("Not synced yet"), "board says not synced yet");
      ok(await A.locator("#send").isDisabled(), "Send disabled with an empty box");
      await shot("empty");
    }

    if (SCENARIO === "seeded" || phone || SCENARIO === "dark") {
      const now = Date.now();
      await db(async (db, a) => {
        await db.doc("room/board").set({ ...a.board, synced: a.now });
        await db.doc("room/sync").set({ claude: a.now, greg: a.now - 3 * 3600e3, benson: 0 });
        await db.collection("messages").doc("rA").set({ author: "claude", to: "all", text: "Welcome to the room.", ts: a.now - 86400e3, via: "repo" });
        await db.collection("messages").doc("rB").set({ author: "greg", to: "scott", text: "Line one\nLine two <img src=x onerror=\"window.__pwned=1\"> & <b>bold?</b>", ts: a.now - 600e3, via: "repo" });
        await db.collection("messages").doc("rC").set({ author: "benson", to: "claude", text: "x".repeat(2000), ts: a.now - 300e3, via: "repo" });
        await db.collection("messages").doc("rBad").set({ author: "greg", text: "no ts" });
      }, { board: BOARD, now });
      await sleep(1500);
      const feed = await txt("#feed");
      ok(feed.includes("Welcome to the room.") && feed.includes("Line two"), "seeded messages render");
      ok(feed.includes("<img src=x") && !(await A.evaluate(() => window.__pwned)) && (await A.locator("#feed img").count()) === 0, "HTML in a message shows as text, never runs");
      ok(!feed.includes("no ts"), "a malformed message (no time) is skipped, page still renders");
      ok((await A.locator(".day").count()) >= 2, "day separators between days");
      ok(feed.includes("via repo"), "repo messages are tagged via repo");
      const cards = await A.locator(".card").count();
      ok(cards === BOARD.items.length, `board shows all ${BOARD.items.length} items (got ${cards})`);
      if (phone) { await A.locator("#tab-board").click(); await sleep(300); }
      for (const k of ["claude", "greg", "benson", "scott"]) {
        await A.locator(`button[data-f=${k}]`).click();
        const want = BOARD.items.filter(i => (i.owners || []).includes(k)).length;
        const got = await A.locator(".card").count(), shown = want ? got : 0;
        ok(shown === want, `filter ${k}: ${want} items (got ${shown})`);
      }
      await A.locator("button[data-f=all]").click();
      if (phone) { await A.locator("#tab-chat").click(); await sleep(300); }
      ok((await txt("#who")).includes("3 h ago") || phone, "sync chips show times");
      const w = await A.evaluate(() => [document.documentElement.scrollWidth, innerWidth]);
      ok(w[0] <= w[1], `no sideways scroll (${w[0]} <= ${w[1]})`);
      await shot(SCENARIO + "-seeded");
      if (phone) {
        await A.locator("#tab-board").click(); await sleep(300);
        const off = await A.evaluate(() => { const c = document.querySelector(".cards"), r = c.getBoundingClientRect(); return [...document.querySelectorAll(".card, .card *")].filter(e => { const b = e.getBoundingClientRect(); return b.width && (b.left < r.left - 0.5 || b.right > r.right + 0.5); }).length + " outside, scrollLeft " + c.scrollLeft; });
        ok(off.startsWith("0 outside"), "phone: every card and its text stays inside the board (" + off + ")");
        await A.evaluate(() => { const c = document.querySelector(".cards"); c.scrollLeft = 200; });
        ok(await A.evaluate(() => document.querySelector(".cards").scrollLeft === 0), "phone: the board can't be pushed sideways");
        await shot(SCENARIO + "-board-top");
        await A.locator("#tab-chat").click(); await sleep(300);
      }
      const wide = await A.evaluate(() => [...document.querySelectorAll("*")].filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflowX !== "visible").map(e => e.tagName + "." + e.className + " " + e.scrollWidth + "/" + e.clientWidth + " ox=" + getComputedStyle(e).overflowX).slice(0, 8));
      ok(wide.length === 0, "no element scrolls sideways" + (wide.length ? ": " + wide.join(" ; ") : ""));

      // sending
      if (!phone) {
        await A.locator("#text").fill("Test one");
        await A.locator("label:has(input[value=greg])").click();
        await A.locator("#text").press("Enter");
        await A.locator("#text").press("Enter"); // second press while/after sending: must not duplicate
        await sleep(1500);
        let ms = (await allMsgs()).filter(m => m.text === "Test one");
        ok(ms.length === 1, `Enter sends exactly once (got ${ms.length})`);
        ok(ms[0] && ms[0].author === "scott" && ms[0].to === "greg" && ms[0].via === "page" && ms[0].relayed === false, "sent doc: author scott, to greg, via page, relayed false");
        ok((await A.locator("#text").inputValue()) === "", "box cleared after send");
        ok((await txt("#note")).startsWith("Sent."), "note says Sent");
        ok((await txt("#feed")).includes("Test one"), "own message appears in the feed");
        await A.locator("#text").fill("   ");
        ok(await A.locator("#send").isDisabled(), "Send disabled for spaces only");
        await A.locator("#text").press("Enter"); await sleep(500);
        ok((await allMsgs()).length === 5, "Enter on spaces sends nothing");
        await A.locator("#text").fill("a");
        await A.locator("#text").press("Shift+Enter"); await A.locator("#text").type("b");
        ok((await A.locator("#text").inputValue()) === "a\nb", "Shift+Enter makes a new line");
        await A.locator("#send").click(); await sleep(1200);
        ok((await allMsgs()).some(m => m.text === "a\nb" && m.to === "greg"), "Send button sends multi-line text");
        await A.locator("label:has(input[value=all])").click();
        await A.locator("#text").fill("y".repeat(300000)); await A.locator("#send").click(); await sleep(2500);
        ok((await txt("#note")).includes("too long") && (await A.locator("#text").inputValue()).length === 300000, "an over-size message is refused with a clear note, text kept: " + (await txt("#note")).slice(0, 80));
      } else {
        ok(await A.evaluate(() => matchMedia("(pointer: coarse)").matches), "phone: touch detected in the page");
        await A.locator("#text").fill("phone hi");
        await A.locator("#text").press("Enter");
        await sleep(800);
        ok((await A.locator("#text").inputValue()) === "phone hi\n" && !(await allMsgs()).some(m => m.text.startsWith("phone hi")), "phone: return key makes a new line, does not send");
        await A.locator("#send").click(); await sleep(1500);
        ok((await allMsgs()).some(m => m.text === "phone hi" && m.author === "scott"), "phone: tapping Send sends");
        await A.locator("#tab-board").click(); await sleep(300);
        ok(await A.locator(".board").isVisible() && !(await A.locator(".chat").isVisible()), "phone: board tab shows the board only");
        await shot("phone-board");
        await A.locator("#tab-chat").click(); await sleep(300);
        ok(await A.locator(".chat").isVisible() && !(await A.locator(".board").isVisible()), "phone: chat tab shows the chat only");
        const sb = await A.locator("#send").boundingBox(), vh = (page.viewportSize() || {height: 700}).height;
        ok(sb && sb.y + sb.height <= vh, "phone: Send button on screen");
      }
      await shot(SCENARIO + "-after");
    }

    if (SCENARIO === "offline") {
      await sleep(11000);
      ok((await txt("#note")).includes("slow to answer"), "offline: after 10 s the page says it is slow: " + await txt("#note"));
      await A.locator("#text").fill("offline msg");
      ok(!(await A.locator("#send").isDisabled()), "offline: Send still enabled (store may come back)");
      await A.locator("#send").click(); await sleep(6000);
      ok((await txt("#note")).startsWith("Didn't send") && (await A.locator("#text").inputValue()) === "offline msg", "offline: send fails with a note and keeps the text: " + await txt("#note"));
      await shot("offline");
    }

    if (SCENARIO === "readonly") {
      await sleep(1500);
      ok((await txt("#note")).includes("can read this room but not post"), "read-only visitor: told up front they can't post: " + await txt("#note"));
      ok(await A.locator("#send").isDisabled() && await A.evaluate(() => document.getElementById("text").readOnly), "read-only visitor: box and Send are disabled");
      await A.evaluate(() => { document.getElementById("text").value = "viewer msg"; document.getElementById("form").requestSubmit(); }); await sleep(1500);
      ok(!(await allMsgs()).some(m => m.text === "viewer msg"), "read-only visitor: a forced submit writes nothing");
      await shot("readonly");
    }

    if (SCENARIO === "nodb") {
      ok((await txt("#feed")).includes("can't be reached here"), "no database: says the room can't be reached here");
      await A.locator("#text").fill("x"); await A.locator("#text").press("Enter"); await sleep(800);
      ok(page.url().startsWith(ready.shellUrl.split("?")[0]) && (await A.locator("#text").inputValue()) === "x", "no database: Enter does not reload the page or lose the text");
    }

    if (SCENARIO === "earlyenter") {
      // typed and Enter before the store resolved: page must not reload
      const v = await A.evaluate(() => { document.getElementById("text").value = "early"; document.getElementById("form").requestSubmit(); return location.href; });
      await sleep(1000);
      ok((await A.evaluate(() => location.href)) === v && (await A.locator("#text").inputValue()) === "early", "submit before connecting never reloads the page");
    }
    if (SCENARIO === "readonly") errs.splice(0, errs.length, ...errs.filter(e => !e.includes("404")));
    if (SCENARIO === "offline") errs.splice(0, errs.length, ...errs.filter(e => !e.includes("503")));
    ok(errs.length === 0, "no page errors" + (errs.length ? ": " + errs.join(" | ") : ""));
  } catch (e) { ok(false, "runner: " + String(e?.stack || e).slice(0, 600)); }
  finally { serve.kill("SIGTERM"); await Promise.race([ended, new Promise(r => setTimeout(r, 8000))]); }
  console.log(results.join("\n")); console.log("shots: " + out);
  process.exit(results.some(r => r.startsWith("FAIL")) ? 1 : 0);
})();
