import { notFound } from 'next/navigation';
import {renderPage,routes,pageTitle} from '../../lib/view.mjs';
export const dynamicParams=false;
export function generateStaticParams(){return routes.map((route:string)=>({slug:route?route.split('/'):[]}));}
export async function generateMetadata({params}:{params:Promise<{slug?:string[]}>}){const {slug}=await params;return {title:pageTitle((slug||[]).join('/'))};}
export default async function Page({params}:{params:Promise<{slug?:string[]}>}){const {slug}=await params;const route=(slug||[]).join('/');if(!routes.includes(route))notFound();return <div dangerouslySetInnerHTML={{__html:renderPage(route)}} />;}
