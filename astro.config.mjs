import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';

// SITE_URL und BASE_PATH setzt der GitHub-Workflow (siehe .github/workflows/deploy.yml).
export default defineConfig({
  output: 'static',
  site: process.env.SITE_URL || undefined,
  base: process.env.BASE_PATH || '/',
  vite: { plugins: [tailwindcss()] },
});
