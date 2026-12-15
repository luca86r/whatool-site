import { getCollection } from 'astro:content';

/** Le versioni, dalla più recente: 2.10 viene dopo 2.9. */
export async function versioni() {
  const all = await getCollection('versioni');
  const n = (v: string) => v.split('.').map(Number);
  return all.sort((a, b) => {
    const [a1, a2] = n(a.data.version), [b1, b2] = n(b.data.version);
    return b1 - a1 || b2 - a2;
  });
}
