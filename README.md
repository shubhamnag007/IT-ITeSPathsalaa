# IT-ITESPATHSALA वेबसाइट (मुफ़्त, अपने-आप अपडेट)

GitHub Actions हर 15 मिनट में आपके YouTube चैनल की फ़ीड जाँचता है और नए वीडियो वेबसाइट पर जोड़ता है। YouTube की फ़ीड और GitHub Pages अपडेट होने में कुछ अतिरिक्त समय लग सकता है।

## सेटअप (एक बार, लगभग 5 मिनट)
1. github.com पर मुफ़्त खाता बनाएँ → **New repository** → नाम रखें (जैसे `itespathsala`) → **Public**।
2. इस फ़ोल्डर की सभी फ़ाइलें (छिपा हुआ `.github` फ़ोल्डर भी) रिपॉज़िटरी में **Upload files** से डालें।
3. `config.json` खोलकर `channel_url` में आपका चैनल लिंक पहले से भरा है (`https://www.youtube.com/@IT-ITeSPathshala`) — इसे बस जाँच लें।
4. **Settings → Pages →** Source: *Deploy from a branch* → Branch: `main` / `(root)` → **Save**।
5. **Actions** टैब → "नए YouTube वीडियो जोड़ें" → **Run workflow** (पहली बार हाथ से)। इससे मौजूदा वीडियो भी वेबसाइट पर आ जाएँगे; आगे नए वीडियो अपने आप जाँचे जाएँगे।
6. 1–2 मिनट में साइट `https://आपका-यूज़रनेम.github.io/रिपॉज़िटरी-नाम/` पर लाइव होगी।

## ध्यान रखें
- YouTube की फ़ीड ताज़ा 15 वीडियो देती है। पहली बार में वही आएँगे; उसके बाद नए वीडियो जुड़ते जाएँगे और videos.json से पुराने वीडियो हटेंगे नहीं।
- अपना डोमेन (जैसे yourname.in) चाहें तो Settings → Pages → Custom domain में जोड़ सकते हैं (डोमेन सशुल्क होता है)।
