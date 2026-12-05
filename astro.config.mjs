import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://www.trustidguide.com',
  output: 'static',
  build: {
    format: 'directory',
  },
});
