// I contenuti del sito (#4). Una versione nuova dell'app è un file nuovo in src/content/versioni/:
// le note sono il «Novità» pubblicato sull'App Store, senza l'ultima riga (l'invito a recensire resta nell'app).
import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const versioni = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/versioni' }),
  schema: z.object({
    version: z.string().regex(/^\d+\.\d+$/),
    /** Il mese di uscita, come si legge («December 2026»), e in forma di data («2026-12»). */
    month: z.string(),
    date: z.string().regex(/^\d{4}-\d{2}$/),
    /** La riga nell'elenco delle novità. */
    line: z.string(),
    /** L'invito sotto il titolo della pagina della versione. */
    intro: z.string(),
    /** Titolo e descrizione per i motori di ricerca; senza, si ricavano dalla riga. */
    title: z.string().optional(),
    description: z.string().optional(),
  }),
});

export const collections = { versioni };
