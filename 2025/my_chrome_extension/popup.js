// Save Gemini API key
document.getElementById('saveKey').addEventListener('click', async () => {
  const key = document.getElementById('apiKey').value.trim();
  if (!key) return alert('Enter a valid API key');
  await chrome.storage.local.set({ apiKey: key });
  document.getElementById('status').innerText = '🔑 API Key saved!';
});

// Summarize current tab
document.getElementById('summarize').addEventListener('click', async () => {
  document.getElementById('status').innerText = '⏳ Summarizing…';
  document.getElementById('summary').innerText = '';

  // 1. Get page content
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  const pageContent = await chrome.tabs.sendMessage(tab.id, { action: 'getContent' });

  // 2. Retrieve API key
  const { apiKey } = await chrome.storage.local.get('apiKey');
  if (!apiKey) {
    document.getElementById('status').innerText = '';
    return alert('Please save your Google API key first.');
  }

  // 3. Send to background for summarization
  chrome.runtime.sendMessage(
    { action: 'summarize', content: pageContent, apiKey },
    (summary) => {
      document.getElementById('status').innerText = '✅ Done!';
      document.getElementById('summary').innerText = summary;
    }
  );
});
