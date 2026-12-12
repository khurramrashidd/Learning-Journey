chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.action !== 'summarize') return;
  const { content, apiKey } = msg;

  (async () => {
    try {
      const resp = await fetch(
        `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${apiKey}`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            // wrap your page text in the required structure
            contents: [{ parts: [{ text: content }] }]
          })
        }
      );
      const data = await resp.json();
      const summary = data.candidates?.[0]?.content?.parts?.[0]?.text
        || 'No summary returned.';
      sendResponse(summary);
    } catch (e) {
      sendResponse('Error: ' + e.message);
    }
  })();

  return true;  // keep the message channel open for async sendResponse
});
