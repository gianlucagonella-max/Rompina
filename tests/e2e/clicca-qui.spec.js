const { test, expect } = require("@playwright/test");
const path = require("path");
const fs = require("fs");
const crypto = require("crypto");

const previewHtml = path.resolve(__dirname, "../../preview/index.html");
const resourcesHtml = path.resolve(
  __dirname,
  "../../TiAmoRompino.app/Contents/Resources/index.html"
);
const fileUrl = "file://" + previewHtml;

function sha256(filePath) {
  return crypto.createHash("sha256").update(fs.readFileSync(filePath)).digest("hex");
}

async function assertPreClick(page) {
  const bg = await page.evaluate(() =>
    getComputedStyle(document.documentElement).getPropertyValue("--bg-yellow").trim()
  );
  expect(bg.toUpperCase()).toBe("#FFE14A");

  const btn = page.getByTestId("clicca-qui");
  await expect(btn).toBeVisible();
  await expect(btn).toHaveText(/CLICCA QUI/i);

  const pulse = await page.evaluate(() => {
    const el = document.getElementById("clickBtn");
    return getComputedStyle(el).animationName;
  });
  expect(pulse).toContain("pulse-btn");

  await expect(page.getByTestId("love-message")).toBeHidden();
}

async function assertRevealed(page) {
  await expect(page.getByTestId("clicca-qui")).toBeHidden();
  const msg = page.getByTestId("love-message");
  await expect(msg).toBeVisible();
  await expect(page.getByTestId("love-phrase")).toHaveText("TI AMO, DAL TUO ROMPINO");
  await expect(page.getByTestId("love-hearts")).toContainText("♥");

  const style = await page.evaluate(() => {
    const el = document.getElementById("loveMsg");
    const cs = getComputedStyle(el);
    return {
      display: cs.display,
      opacity: parseFloat(cs.opacity),
      hasShow: el.classList.contains("show"),
    };
  });
  expect(style.display).toBe("block");
  expect(style.opacity).toBeGreaterThan(0.9);
  expect(style.hasShow).toBe(true);
}

test.describe("Ti Amo Rompino HTML", () => {
  test("HTML is self-contained (no network / server deps)", () => {
    const html = fs.readFileSync(previewHtml, "utf8");
    expect(html).not.toMatch(/\bfetch\s*\(/);
    expect(html).not.toMatch(/XMLHttpRequest/);
    expect(html).not.toMatch(/https?:\/\//);
    expect(html).not.toMatch(/localhost|127\.0\.0\.1/);
    expect(html).toMatch(/CLICCA QUI/);
    expect(html).toMatch(/TI AMO, DAL TUO ROMPINO/);
  });

  test("Resources/index.html matches preview/index.html", () => {
    expect(fs.existsSync(previewHtml)).toBe(true);
    expect(fs.existsSync(resourcesHtml)).toBe(true);
    expect(sha256(resourcesHtml)).toBe(sha256(previewHtml));
  });

  test("launcher is HTML-only (opens index.html, no Python)", () => {
    const launcher = fs.readFileSync(
      path.resolve(__dirname, "../../TiAmoRompino.app/Contents/MacOS/TiAmoRompino"),
      "utf8"
    );
    expect(launcher).toMatch(/open -a Safari/);
    expect(launcher).toMatch(/Resources\/index\.html/);
    expect(launcher).not.toMatch(/\bpython3?\b|\bhttp\.server\b|\bTIAMO_USE_TK\b|\bapp\.py\b/);
    expect(
      fs.existsSync(
        path.resolve(__dirname, "../../TiAmoRompino.app/Contents/Resources/app.py")
      )
    ).toBe(false);
  });

  test("yellow + pulsing CLICCA QUI before click", async ({ page }) => {
    await page.goto(fileUrl);
    await assertPreClick(page);
  });

  test("click reveals love message with hearts", async ({ page }) => {
    await page.goto(fileUrl);
    await assertPreClick(page);
    await page.getByTestId("clicca-qui").click({ force: true });
    await assertRevealed(page);
    await page.waitForTimeout(600);
    const floating = await page.locator(".floating-heart").count();
    expect(floating).toBeGreaterThan(0);
  });

  test("Enter key reveals love message", async ({ page }) => {
    await page.goto(fileUrl);
    await page.getByTestId("clicca-qui").focus();
    await page.keyboard.press("Enter");
    await assertRevealed(page);
  });

  test("Space key reveals love message", async ({ page }) => {
    await page.goto(fileUrl);
    await page.getByTestId("clicca-qui").focus();
    await page.keyboard.press(" ");
    await assertRevealed(page);
  });

  test("reveal stays visible after delay (no opacity trap)", async ({ page }) => {
    await page.goto(fileUrl);
    await page.getByTestId("clicca-qui").click({ force: true });
    await assertRevealed(page);
    await page.waitForTimeout(1200);
    await assertRevealed(page);
  });

  test("Resources copy works via file URL", async ({ page }) => {
    await page.goto("file://" + resourcesHtml);
    await page.getByTestId("clicca-qui").click({ force: true });
    await assertRevealed(page);
  });
});
