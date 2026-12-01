import { defineConfig } from '@playwright/test'

export default defineConfig({
    testDir: './e2e',
    use: { channel: 'chrome' },   // drive the installed Google Chrome: Playwright's own Chromium does not support macOS 13
})
