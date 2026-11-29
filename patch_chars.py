import json

with open('/data/user/0/ai.antigem/files/home/projects/flappy-neon-game/assets/chars_data.json') as f:
    chars = json.load(f)

with open('/data/user/0/ai.antigem/files/home/projects/flappy-neon-game/index.html') as f:
    html = f.read()

# Selector UI CSS
selector_css = """
    /* Character Selector Modal & HUD */
    .char-select-section {
      width: 100%;
      margin: 10px 0 16px 0;
      display: flex;
      flex-direction: column;
      align-items: center;
    }
    .char-select-title {
      font-size: 11px;
      color: #38bdf8;
      font-weight: 800;
      letter-spacing: 1.5px;
      margin-bottom: 8px;
      text-transform: uppercase;
    }
    .char-list {
      display: flex;
      gap: 10px;
      overflow-x: auto;
      padding: 6px 10px;
      max-width: 100%;
      scrollbar-width: none;
    }
    .char-list::-webkit-scrollbar {
      display: none;
    }
    .char-card {
      position: relative;
      width: 52px;
      height: 52px;
      border-radius: 50%;
      border: 2px solid #334155;
      background: #0f172a;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
      flex-shrink: 0;
      overflow: hidden;
    }
    .char-card img {
      width: 100%;
      height: 100%;
      object-fit: cover;
    }
    .char-card.selected {
      border-color: #00f2fe;
      box-shadow: 0 0 15px #00f2fe;
      transform: scale(1.12);
    }
    .char-name-label {
      font-size: 12px;
      font-weight: 700;
      color: #e2e8f0;
      margin-top: 6px;
      min-height: 16px;
    }
"""

selector_html = """
      <!-- Character Selection Carousel -->
      <div class="char-select-section">
        <div class="char-select-title">CHOOSE YOUR NAKUL AVATAR</div>
        <div class="char-list" id="char-list"></div>
        <div class="char-name-label" id="char-name-label">Money Boss Nakul</div>
      </div>
"""

html = html.replace('</style>', selector_css + '\n  </style>')
html = html.replace('<button class="btn-start" id="btn-play">START GAME</button>', selector_html + '      <button class="btn-start" id="btn-play">START GAME</button>')

chars_js = """
    // Characters Data
    const CHARACTERS = """ + json.dumps(chars) + """;
    let selectedCharIndex = 0;
    const playerImages = CHARACTERS.map(c => {
      const img = new Image();
      img.src = c.src;
      return img;
    });

    const charListContainer = document.getElementById('char-list');
    const charNameLabel = document.getElementById('char-name-label');

    function renderCharSelector() {
      if (!charListContainer) return;
      charListContainer.innerHTML = '';
      CHARACTERS.forEach((c, idx) => {
        const card = document.createElement('div');
        card.className = 'char-card' + (idx === selectedCharIndex ? ' selected' : '');
        const cardImg = document.createElement('img');
        cardImg.src = c.src;
        cardImg.alt = c.name;
        card.appendChild(cardImg);
        
        const selectHandler = (e) => {
          if (e) {
            e.stopPropagation();
            e.preventDefault();
          }
          selectedCharIndex = idx;
          charNameLabel.innerText = c.name;
          document.querySelectorAll('.char-card').forEach((el, i) => {
            if (i === idx) el.classList.add('selected');
            else el.classList.remove('selected');
          });
        };

        card.onclick = selectHandler;
        card.ontouchstart = selectHandler;
        card.onpointerdown = selectHandler;
        charListContainer.appendChild(card);
      });
      if (charNameLabel) charNameLabel.innerText = CHARACTERS[selectedCharIndex].name;
    }

    renderCharSelector();
"""

html = html.replace('if (playerImg.complete && playerImg.naturalWidth > 0) {', """const activeImg = playerImages[selectedCharIndex];
        if (activeImg && activeImg.complete && activeImg.naturalWidth > 0) {""")
html = html.replace('ctx.drawImage(playerImg, -size / 2, -size / 2, size, size);', 'ctx.drawImage(activeImg, -size / 2, -size / 2, size, size);')

html = html.replace('// Main Game Loop', chars_js + '\n    // Main Game Loop')

with open('/data/user/0/ai.antigem/files/home/projects/flappy-neon-game/index.html', 'w') as f:
    f.write(html)

# Update App.js
app_code = f"""import React from 'react';
import {{ StyleSheet, View, SafeAreaView }} from 'react-native';
import {{ WebView }} from 'react-native-webview';
import {{ StatusBar }} from 'expo-status-bar';

const GAME_HTML = {json.dumps(html)};

export default function App() {{
  return (
    <SafeAreaView style={{styles.container}}>
      <StatusBar hidden />
      <WebView
        originWhitelist={{['*']}}
        source={{{{ html: GAME_HTML }}}}
        style={{styles.webview}}
        javaScriptEnabled={{true}}
        domStorageEnabled={{true}}
        allowsInlineMediaPlayback={{true}}
        mediaPlaybackRequiresUserAction={{false}}
        scrollEnabled={{false}}
        bounces={{false}}
        overScrollMode="never"
      />
    </SafeAreaView>
  );
}}

const styles = StyleSheet.create({{
  container: {{
    flex: 1,
    backgroundColor: '#070913',
  }},
  webview: {{
    flex: 1,
    backgroundColor: '#070913',
  }},
}});
"""

with open('/data/user/0/ai.antigem/files/home/projects/my-first-app/App.js', 'w') as f:
    f.write(app_code)

print('Success: 5 Characters Carousel Integrated!')
