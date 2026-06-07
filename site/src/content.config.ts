import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const chapters = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/chapters' }),
  schema: z.object({
    chapter: z.number(),
    title: z.string(),
    slug: z.string(),
    summary: z.string(),
    demos: z.array(z.string()),
    order: z.number(),
  }),
});

export const collections = {
  chapters,
};
