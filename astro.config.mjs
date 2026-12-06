import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import remarkSectionIndex from './src/plugins/remark-section-index.mjs';

export default defineConfig({
  site: 'https://www.trustidguide.com',
  output: 'static',
  build: {
    format: 'directory',
  },
  // The blog post links to its planned Notion slug; keep that address working.
  redirects: {
    '/learn/blog/eudi-wallet-2026-readiness': '/learn/blog/blog-posts/will-the-eudi-wallet-really-be-ready-by-2026/',
  },
  integrations: [sitemap()],
  markdown: {
    remarkPlugins: [remarkSectionIndex],
  },
});
