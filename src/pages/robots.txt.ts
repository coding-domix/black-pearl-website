// Vorschau (LIVE nicht gesetzt): Suchmaschinen aussperren. Live-Build: alles erlaubt.
export function GET() {
  const live = import.meta.env.PUBLIC_LIVE === '1';
  return new Response(live ? 'User-agent: *\nAllow: /\n' : 'User-agent: *\nDisallow: /\n', {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
}
