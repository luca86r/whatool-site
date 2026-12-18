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

/** Gli articoli della guida (#11): un file per articolo e per lingua. Il testo è MDX, con i componenti di src/components/guida. */
const guida = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/guida' }),
  schema: z.object({
    group: z.string(),
    title: z.string(),
    description: z.string(),
    h1: z.string(),
    /** La risposta breve sotto il titolo. */
    lead: z.string(),
    /** L'invito a installare prima di cominciare: il testo fra parentesi quadre è il link all'App Store. */
    install: z.string().optional(),
    /** Il secondo pulsante: etichetta e ancora. */
    jump: z.tuple([z.string(), z.string()]),
    /** Falso dove chi legge ha già l'app: il pulsante dell'App Store lascia il posto al secondo. */
    heroStore: z.boolean().default(true),
    /** Le catture dell'hero: la principale, quella davanti, e che cosa mostrano. */
    main: z.string(),
    note: z.string().optional(),
    label: z.string(),
    related: z.array(z.tuple([z.enum(['export', 'line', 'open', 'search', 'old', 'merge', 'purchases', 'help']), z.string()])),
    close: z.object({ title: z.string(), line: z.string() }),
  }),
});

export const collections = { versioni, guida };
