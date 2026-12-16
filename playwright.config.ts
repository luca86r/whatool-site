// I controlli del rendering nei tre motori più diffusi: Chromium (Chrome, Edge), Firefox e WebKit (il motore di Safari).
// Aprono il sito costruito (dist/, con astro preview) e misurano ciò che una foto non dice: sovrapposizioni, righe che
// si spostano, immagini che non arrivano. Girano nella pipeline (.github/workflows/controlli.yml), dopo npm run build.
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: 'tests',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 1 : 0,
  reporter: process.env.CI ? [['list'], ['html', { open: 'never' }]] : 'list',
  use: { baseURL: 'http://127.0.0.1:4329', trace: 'retain-on-failure' },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
    { name: 'webkit', use: { ...devices['Desktop Safari'] } },
  ],
  webServer: { command: 'npx astro preview --host 127.0.0.1 --port 4329', url: 'http://127.0.0.1:4329/en/', reuseExistingServer: !process.env.CI },
});
