# InfoQ - Access Profile Audit

## Tujuan

- menguji apakah beberapa profil request yang masih wajar untuk crawler Python bisa mengakses endpoint utama InfoQ
- membedakan antara blokir pada satu endpoint tertentu vs blokir yang konsisten lintas endpoint

## Endpoint yang Diuji

- `https://www.infoq.com/`
- `https://www.infoq.com/robots.txt`
- `https://www.infoq.com/sitemap.xml`
- `https://www.infoq.com/feed/`
- `https://www.infoq.com/news/`

## Profil Request yang Diuji

- `python_default_headers`
- `browser_like_minimal`
- `browser_like_navigation`

## Hasil

### `python_default_headers` -> `https://www.infoq.com/`

- Status: `405`
- Final URL: `https://www.infoq.com/`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `python_default_headers` -> `https://www.infoq.com/robots.txt`

- Status: `405`
- Final URL: `https://www.infoq.com/robots.txt`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `python_default_headers` -> `https://www.infoq.com/sitemap.xml`

- Status: `405`
- Final URL: `https://www.infoq.com/sitemap.xml`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `python_default_headers` -> `https://www.infoq.com/feed/`

- Status: `405`
- Final URL: `https://www.infoq.com/feed/`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `python_default_headers` -> `https://www.infoq.com/news/`

- Status: `405`
- Final URL: `https://www.infoq.com/news/`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_minimal` -> `https://www.infoq.com/`

- Status: `405`
- Final URL: `https://www.infoq.com/`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_minimal` -> `https://www.infoq.com/robots.txt`

- Status: `405`
- Final URL: `https://www.infoq.com/robots.txt`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_minimal` -> `https://www.infoq.com/sitemap.xml`

- Status: `405`
- Final URL: `https://www.infoq.com/sitemap.xml`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_minimal` -> `https://www.infoq.com/feed/`

- Status: `405`
- Final URL: `https://www.infoq.com/feed/`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_minimal` -> `https://www.infoq.com/news/`

- Status: `405`
- Final URL: `https://www.infoq.com/news/`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_navigation` -> `https://www.infoq.com/`

- Status: `405`
- Final URL: `https://www.infoq.com/`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_navigation` -> `https://www.infoq.com/robots.txt`

- Status: `405`
- Final URL: `https://www.infoq.com/robots.txt`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_navigation` -> `https://www.infoq.com/sitemap.xml`

- Status: `405`
- Final URL: `https://www.infoq.com/sitemap.xml`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_navigation` -> `https://www.infoq.com/feed/`

- Status: `405`
- Final URL: `https://www.infoq.com/feed/`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

### `browser_like_navigation` -> `https://www.infoq.com/news/`

- Status: `405`
- Final URL: `https://www.infoq.com/news/`
- Content-Type: `text/html; charset=UTF-8`
- Server: `awselb/2.0`
- Body length: `2103` byte
- Title: `Human Verification`
- Human verification detected: `True`
- Error: `HTTP Error 405: Not Allowed`
- Preview:
```text
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Human Verification</title>
    <style>
        body {
            font-family: "Arial";
        }
    </style>
    <script type="text/javascript">
    window.awsWafCookieDomainList = [];
    window.gokuProps = {
"key":"AQIDAHjcYu/GjX+QlghicBgQ/7bFaQ
```

## Kesimpulan

- `15` dari `15` kombinasi request menampilkan pola human verification.
- Jika beberapa profil request browser-like tetap mendapat halaman verifikasi yang sama, berarti masalahnya bukan sekadar user-agent kosong.
- Dalam audit ini, endpoint utama InfoQ belum bisa dianggap stable untuk automation Python biasa.
