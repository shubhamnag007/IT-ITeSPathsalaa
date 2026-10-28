# IT-ITESPATHSALA वेबसाइट (अपने-आप अपडेट)

GitHub Actions वेबसाइट को GitHub Pages पर प्रकाशित करता है और हर 15 मिनट में
सार्वजनिक YouTube चैनल फ़ीड जाँचता है। नए वीडियो `videos.json` में जोड़े जाते हैं;
पुराने वीडियो सुरक्षित रहते हैं। YouTube फ़ीड और Pages अपडेट होने में कुछ अतिरिक्त
समय लग सकता है।

## एक बार का सेटअप
1. `.github` और `scripts` फ़ोल्डर सहित इस रिपॉज़िटरी को GitHub पर push करें।
2. `config.json` में चैनल लिंक जाँचें। Updater चैनल ID `videos.json` के
   `channel.id` से पढ़ता है।
3. **Settings → Pages** में build and deployment source को **GitHub Actions** चुनें।
4. **Actions** में **Publish website and update videos** खोलकर पहली बार
   **Run workflow** चलाएँ। यह मौजूदा नवीनतम वीडियो जोड़ेगा और वेबसाइट प्रकाशित करेगा।
5. लाइव URL **Settings → Pages** में मिलेगा। इस रिपॉज़िटरी का URL है:
   `https://shubhamnag007.github.io/IT-ITeSPathsalaa/`

Workflow `main` पर push और हर 15 मिनट में भी चलता है। नए वीडियो `videos.json` में
सहेजकर वेबसाइट फिर से प्रकाशित की जाती है। GitHub scheduled runs में देरी कर सकता
है। YouTube फ़ीड केवल नवीनतम 15 वीडियो देती है, इसलिए पहली बार workflow चलाकर सूची
भरें; आगे के runs पहले से सहेजे गए वीडियो नहीं हटाएँगे।
