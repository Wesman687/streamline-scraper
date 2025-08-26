/**

Unified fetcher that routes calls through the api. subdomain to backend /api.

Reads base from NEXT_PUBLIC_API_BASE.
*/
export interface ApiError { error: { code: string; message: string; details?: unknown } }

const base = process.env.NEXT_PUBLIC_API_BASE ?? "https://api.localhost";

export async function apiFetch<T>(path: string, init?: RequestInit): Promise<T> {
const url = new URL(path.startsWith("/") ? path : /${path}, base).toString();
const res = await fetch(url, {
headers: { "Content-Type": "application/json", ...(init?.headers || {}) },
...init,
});
const text = await res.text();
const data = text ? JSON.parse(text) : {};
if (!res.ok) {
const err: ApiError = (data as any)?.error
? (data as any)
: { error: { code: "HTTP_ERROR", message: String(text || res.statusText) } };
throw err;
}
return data as T;
}
