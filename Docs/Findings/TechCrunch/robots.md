# TechCrunch - Robots

## Sumber

- `https://techcrunch.com/robots.txt`

## Hasil Pemeriksaan

- Status HTTP: `200`
- Final URL: `https://techcrunch.com/robots.txt`
- Content-Type: `text/plain; charset=utf-8`
- Jumlah grup user-agent yang terlihat: `14`
- Jumlah sitemap yang diumumkan: `2`

## Aturan untuk `User-agent: *`

- Jumlah blok wildcard yang terlihat: `1`

### Blok Wildcard 1

Allow:
- `/wp-admin/admin-ajax.php`
Disallow:
- `/wp-admin/`
- `/wp-json/`
- `/search/`
- `/?s=`
- `/*?customize_changeset_uuid=*`

## Sitemap yang Diumumkan

- `https://techcrunch.com/sitemap.xml`
- `https://techcrunch.com/news-sitemap.xml`

## Preview Response

```text
User-agent: *
Disallow: /wp-admin/
Disallow: /wp-json/
Allow: /wp-admin/admin-ajax.php
Disallow: /search/
Disallow: /?s=
Disallow: /*?customize_changeset_uuid=*

User-agent: anthropic-ai
Disallow: /

User-agent: Applebot-Extended
Disallow: /

User-agent: Bytespider
Disallow: /

User-agent: CCBot
Disallow: /

User-agent: ChatGPT-User
Disallow: /

User-agent: Claude-Web
User-agent: ClaudeBot
Disallow: /

User-agent: cohere-ai
Disallow: /

User-agent: Diffbot
Disallow: /

User-agent: FacebookBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: GPTBot
Disallow: /

User-agent: omgili
Disallow: /

Sitemap: https://techcrunch.com/sitemap.xml
Sitemap: https://techcrunch.com/news-sitemap.xml
	
```
