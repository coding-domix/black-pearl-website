// Pfade funktionieren auch unter einem Unterpfad (GitHub Pages ohne eigene Domain).
export const url = (p: string) => import.meta.env.BASE_URL.replace(/\/$/, '') + p;
