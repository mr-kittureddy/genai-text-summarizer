document.getElementById('summarizeBtn').addEventListener('click', async () => {
    const inputText = document.getElementById('inputText').value;
  
    const response = await fetch('http://127.0.0.1:8000/summarize', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ text: inputText })
    });
  
    if (response.ok) {
      const data = await response.json();
      document.getElementById('outputSummary').innerText = data.summary;
    } else {
      alert('Error summarizing text');
    }
  });
  