import type { Metadata } from 'next';
import type { ReactNode } from 'react';
export const metadata: Metadata = {title:'Mellow — Redesign conceitual',description:'Estudo independente de UX/UI para uma cidade mais conectada.',robots:{index:false,follow:false}};
export default function RootLayout({children}:{children:ReactNode}){return <html lang="pt-BR"><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap" /><link rel="stylesheet" href="/assets/site.css" /></head><body>{children}<script type="module" src="/assets/site.mjs" /></body></html>}
