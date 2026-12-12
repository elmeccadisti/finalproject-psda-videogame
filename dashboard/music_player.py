from pathlib import Path
import base64

import streamlit as st
import streamlit.components.v1 as components


def render_music_player():
    """
    Menampilkan pemutar backsound PIXELVAULT di area global aplikasi.

    Letakkan file audio di:
        assets/pixelvault_8bit_backsound.wav

    Audio diputar setelah pengguna menekan tombol Play karena browser
    biasanya memblokir autoplay dengan suara.
    """
    project_root = Path(__file__).resolve().parents[1]
    audio_path = project_root / "assets" / "pixelvault_8bit_backsound.wav"

    if not audio_path.exists():
        st.warning(
            "File backsound tidak ditemukan. Letakkan "
            "'pixelvault_8bit_backsound.wav' di folder assets/."
        )
        return

    audio_base64 = base64.b64encode(audio_path.read_bytes()).decode("ascii")

    player_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="utf-8">
      <meta name="viewport" content="width=device-width, initial-scale=1">
      <style>
        * {{ box-sizing: border-box; }}
        html, body {{
          margin: 0;
          padding: 0;
          width: 100%;
          background: transparent;
          overflow: hidden;
          font-family: 'Courier New', monospace;
        }}
        .player-wrap {{
          width: 100%;
          min-height: 66px;
          display: flex;
          justify-content: flex-end;
          align-items: center;
          padding: 5px 2px 8px;
        }}
        .player {{
          display: flex;
          align-items: center;
          gap: 11px;
          padding: 9px 12px;
          background: linear-gradient(135deg, #11152E, #171D3F);
          border: 2px solid #4B6BFF;
          border-radius: 5px;
          box-shadow: 0 3px 0 #182052, 0 0 13px rgba(75, 107, 255, .20);
          color: #F5F3FF;
          max-width: 100%;
        }}
        .track {{
          display: flex;
          flex-direction: column;
          gap: 3px;
          min-width: 105px;
        }}
        .track-title {{
          color: #FFD84D;
          font-size: 11px;
          font-weight: 900;
          letter-spacing: 1px;
        }}
        .track-sub {{
          color: #9DA4C9;
          font-size: 10px;
        }}
        button {{
          border: 2px solid #48E6E6;
          background: #1B2459;
          color: #F5F3FF;
          border-radius: 4px;
          min-width: 72px;
          padding: 7px 9px;
          font: bold 11px 'Courier New', monospace;
          cursor: pointer;
          white-space: nowrap;
        }}
        button:hover {{
          background: #25368A;
          box-shadow: 0 0 9px rgba(72, 230, 230, .35);
        }}
        .volume {{
          display: flex;
          align-items: center;
          gap: 6px;
          color: #48E6E6;
          font-size: 11px;
        }}
        input[type="range"] {{
          width: 76px;
          accent-color: #48E6E6;
          cursor: pointer;
        }}
        .loop {{
          display: flex;
          align-items: center;
          gap: 4px;
          color: #9DA4C9;
          font-size: 10px;
          white-space: nowrap;
        }}
        .loop input {{ accent-color: #FF5CA8; }}
        @media (max-width: 520px) {{
          .player-wrap {{ justify-content: center; }}
          .player {{ gap: 7px; padding: 8px; }}
          .track {{ min-width: 82px; }}
          .track-title {{ font-size: 9px; }}
          .track-sub {{ font-size: 9px; }}
          button {{ min-width: 62px; padding: 7px 6px; }}
          input[type="range"] {{ width: 55px; }}
        }}
      </style>
    </head>
    <body>
      <div class="player-wrap">
        <div class="player">
          <div class="track">
            <div class="track-title">♪ PIXELVAULT BGM</div>
            <div class="track-sub" id="status">RETRO ARCADE • PAUSED</div>
          </div>
          <button id="playButton" type="button">▶ PLAY</button>
          <label class="volume" title="Volume">
            ♪
            <input id="volume" type="range" min="0" max="1" step="0.01" value="0.35">
          </label>
          <label class="loop" title="Ulangi backsound">
            <input id="loop" type="checkbox" checked>
            LOOP
          </label>
        </div>
      </div>

      <audio id="bgm" preload="auto" loop>
        <source src="data:audio/wav;base64,{audio_base64}" type="audio/wav">
      </audio>

      <script>
        const audio = document.getElementById("bgm");
        const playButton = document.getElementById("playButton");
        const statusText = document.getElementById("status");
        const volumeSlider = document.getElementById("volume");
        const loopToggle = document.getElementById("loop");

        // Simpan preferensi volume dan status loop selama browser session.
        try {{
          const savedVolume = sessionStorage.getItem("pv_bgm_volume");
          const savedLoop = sessionStorage.getItem("pv_bgm_loop");
          if (savedVolume !== null) volumeSlider.value = savedVolume;
          if (savedLoop !== null) loopToggle.checked = savedLoop === "true";
        }} catch (error) {{}}

        audio.volume = Number(volumeSlider.value);
        audio.loop = loopToggle.checked;

        function updatePlayer() {{
          if (audio.paused) {{
            playButton.textContent = "▶ PLAY";
            statusText.textContent = "RETRO ARCADE • PAUSED";
          }} else {{
            playButton.textContent = "Ⅱ PAUSE";
            statusText.textContent = "RETRO ARCADE • PLAYING";
          }}
        }}

        playButton.addEventListener("click", async () => {{
          if (audio.paused) {{
            try {{
              await audio.play();
            }} catch (error) {{
              statusText.textContent = "CLICK PLAY TO START";
            }}
          }} else {{
            audio.pause();
          }}
          updatePlayer();
        }});

        volumeSlider.addEventListener("input", () => {{
          audio.volume = Number(volumeSlider.value);
          try {{
            sessionStorage.setItem("pv_bgm_volume", volumeSlider.value);
          }} catch (error) {{}}
        }});

        loopToggle.addEventListener("change", () => {{
          audio.loop = loopToggle.checked;
          try {{
            sessionStorage.setItem("pv_bgm_loop", String(loopToggle.checked));
          }} catch (error) {{}}
        }});

        audio.addEventListener("play", updatePlayer);
        audio.addEventListener("pause", updatePlayer);
        audio.addEventListener("ended", updatePlayer);
        updatePlayer();
      </script>
    </body>
    </html>
    """

    components.html(
        player_html,
        height=78,
        scrolling=False,
    )
