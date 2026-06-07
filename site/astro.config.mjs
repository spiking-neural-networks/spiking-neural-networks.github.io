// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import react from '@astrojs/react';
import remarkGfm from 'remark-gfm';
import rehypeSlug from 'rehype-slug';
import { remarkFootnoteRefs } from './src/plugins/remark-footnote-refs.js';

// https://astro.build/config
export default defineConfig({
  site: 'https://spiking-neural-networks.github.io',
  integrations: [mdx(), react()],
  markdown: {
    remarkPlugins: [remarkGfm, remarkFootnoteRefs],
    rehypePlugins: [rehypeSlug],
  },
});
