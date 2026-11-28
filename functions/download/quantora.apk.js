export async function onRequestGet() {
  const url = "https://github.com/alihassan9808/AI-Trading-App/releases/latest/download/quantora.apk";
  try {
    const upstream = await fetch(url, {redirect:"follow"});
    if (!upstream.ok) return new Response("APK not yet available. Please try again later.", {status:503});
    return new Response(upstream.body, {headers:{"Content-Type":"application/vnd.android.package-archive","Content-Disposition":"attachment; filename=quantora.apk","Cache-Control":"no-store","X-Content-Type-Options":"nosniff"}});
  } catch { return new Response("Download temporarily unavailable.", {status:503}); }
}