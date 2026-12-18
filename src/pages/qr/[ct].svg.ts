// I codici QR verso l'App Store (#9), uno per tipo di pagina, ognuno con il suo token di campagna: /qr/en-home-qr.svg…
// Nascono alla costruzione dallo stesso indirizzo dei pulsanti (store), e scripts/controlla.mjs li rilegge.
import type { APIRoute } from 'astro';
import QRCode from 'qrcode';
import { QR_PAGES, store } from '../../lib/site';

export const getStaticPaths = () => QR_PAGES.map((p) => ({ params: { ct: `en-${p}-qr` } }));

const QUIET = 4;   // il margine bianco che lo standard chiede attorno al codice, in moduli
export const GET: APIRoute = ({ params }) => {
  const { modules } = QRCode.create(store(params.ct!), { errorCorrectionLevel: 'M' });
  const n = modules.size + QUIET * 2;
  let path = '';
  for (let y = 0; y < modules.size; y++) for (let x = 0; x < modules.size; x++) if (modules.get(y, x)) path += `M${x + QUIET} ${y + QUIET}h1v1h-1z`;
  return new Response(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${n} ${n}" shape-rendering="crispEdges"><rect width="${n}" height="${n}" fill="#fff"/><path fill="#1d2219" d="${path}"/></svg>`,
    { headers: { 'Content-Type': 'image/svg+xml' } });
};
