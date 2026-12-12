chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.action === 'getContent') {
    // Extract page paragraphs or fallback to body text
    const text = Array.from(document.querySelectorAll('p'))
      .map(el => el.innerText)
      .join('\n\n');
    sendResponse(text || document.body.innerText);
  }
});
