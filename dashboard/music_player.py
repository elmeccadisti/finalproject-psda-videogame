
from pathlib import Path
import base64

import streamlit as st
import streamlit.components.v1 as components


def render_music_player():
    """
    Menampilkan pemutar backsound PIXELVAULT.

    File audio:
        assets/pixelvault_8bit_backsound.wav
    """

    project_root = Path(__file__).resolve().parents[1]

    audio_path = (
        project_root
        / "assets"
        / "pixelvault_8bit_backsound.wav"
    )

    if not audio_path.exists():
        st.warning(
            "File backsound tidak ditemukan. "
            "Pastikan pixelvault_8bit_backsound.wav "
            "berada di folder assets/."
        )
        return

    audio_base64 = base64.b64encode(
        audio_path.read_bytes()
    ).decode("ascii")

    player_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="utf-8">
      <meta name="viewport" content="width=device-width, initial-scale=1">

      <style>
        * {{
          box-sizing: border-box;
        }}

        html, body {{
          margin: 0;
          padding: 0;
          width: 100%;
          height: 100%;
          overflow: hidden;
          background: transparent;
          font-family: 'Courier New', monospace;
        }}

        .player-wrap {{
          width: 100%;
          height: 100%;
          min-height: 100px;

          display: flex;
          justify-content: flex-end;
          align-items: center;

          padding: 8px 4px 12px;
        }}

        .player {{
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 11px;
          padding: 10px 13px;

          background: linear-gradient(
            135deg,
            #11152E,
            #171D3F
          );

          border: 2px solid #4B6BFF;
          border-radius: 5px;

          box-shadow:
            0 3px 0 #182052,
            0 0 13px rgba(75, 107, 255, .25);

          color: #F5F3FF;
          max-width: 100%;
        }}

        .track {{
          display: flex;
          flex-direction: column;
          gap: 4px;
          min-width: 115px;
        }}

        .track-title {{
          color: #FFD84D;
          font-size: 11px;
          font-weight: 900;
          letter-spacing: 1px;
          white-space: nowrap;
        }}

        .track-sub {{
          color: #9DA4C9;
          font-size: 10px;
          white-space: nowrap;
        }}

        button {{
          border: 2px solid #48E6E6;
          background: #1B2459;
          color: #F5F3FF;
          border-radius: 4px;
          min-width: 75px;
          padding: 8px 10px;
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
          width: 75px;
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

        .loop input {{
          accent-color: #FF5CA8;
        }}

        @media (max-width: 600px) {{

          .player-wrap {{
            justify-content: center;
          }}

          .player {{
            gap: 7px;
            padding: 8px;
          }}

          .track {{
            min-width: 85px;
          }}

          .track-title {{
            font-size: 9px;
          }}

          .track-sub {{
            font-size: 9px;
          }}

          button {{
            min-width: 62px;
            padding: 7px 6px;
            font-size: 9px;
          }}

          input[type="range"] {{
            width: 48px;
          }}
        }}
      </style>
    </head>

    <body>

      <div class="player-wrap">

        <div class="player">

          <div class="track">

            <div class="track-title">
              ♪ PIXELVAULT BGM
            </div>

            <div class="track-sub" id="status">
              RETRO ARCADE • PAUSED
            </div>

          </div>

          <button id="playButton" type="button">
            ▶ PLAY
          </button>

          <label class="volume" title="Volume">

            ♪

            <input
              id="volume"
              type="range"
              min="0"
              max="1"
              step="0.01"
              value="0.35"
            >

          </label>

          <label class="loop" title="Ulangi backsound">

            <input
              id="loop"
              type="checkbox"
              checked
            >

            LOOP

          </label>

        </div>

      </div>

      <audio id="bgm" preload="auto" loop>

        <source
          src="data:audio/wav;base64,{audio_base64}"
          type="audio/wav"
        >

      </audio>

      <script>

        const audio = document.getElementById("bgm");

        const playButton =
          document.getElementById("playButton");

        const statusText =
          document.getElementById("status");

        const volumeSlider =
          document.getElementById("volume");

        const loopToggle =
          document.getElementById("loop");


        // =================================
        // LOAD SAVED PREFERENCES
        // =================================

        try {{

          const savedVolume =
            sessionStorage.getItem("pv_bgm_volume");

          const savedLoop =
            sessionStorage.getItem("pv_bgm_loop");

          if (savedVolume !== null) {{
            volumeSlider.value = savedVolume;
          }}

          if (savedLoop !== null) {{
            loopToggle.checked = savedLoop === "true";
          }}

        }} catch (error) {{}}


        audio.volume = Number(volumeSlider.value);

        audio.loop = loopToggle.checked;


        // =================================
        // UPDATE PLAYER DISPLAY
        // =================================

        function updatePlayer() {{

          if (audio.paused) {{

            playButton.textContent = "▶ PLAY";

            statusText.textContent =
              "RETRO ARCADE • PAUSED";

          }} else {{

            playButton.textContent = "Ⅱ PAUSE";

            statusText.textContent =
              "RETRO ARCADE • PLAYING";

          }}

        }}


        // =================================
        // PLAY / PAUSE
        // =================================

        playButton.addEventListener(
          "click",
          async () => {{

            if (audio.paused) {{

              try {{

                await audio.play();

              }} catch (error) {{

                statusText.textContent =
                  "CLICK PLAY TO START";

              }}

            }} else {{

              audio.pause();

            }}

            updatePlayer();

          }}
        );


        // =================================
        // VOLUME CONTROL
        // =================================

        volumeSlider.addEventListener(
          "input",
          () => {{

            audio.volume =
              Number(volumeSlider.value);

            try {{

              sessionStorage.setItem(
                "pv_bgm_volume",
                volumeSlider.value
              );

            }} catch (error) {{}}

          }}
        );


        // =================================
        // LOOP CONTROL
        // =================================

        loopToggle.addEventListener(
          "change",
          () => {{

            audio.loop = loopToggle.checked;

            try {{

              sessionStorage.setItem(
                "pv_bgm_loop",
                String(loopToggle.checked)
              );

            }} catch (error) {{}}

          }}
        );


        // =================================
        // AUDIO EVENTS
        // =================================

        audio.addEventListener(
          "play",
          updatePlayer
        );

        audio.addEventListener(
          "pause",
          updatePlayer
        );

        audio.addEventListener(
          "ended",
          updatePlayer
        );


        updatePlayer();

      </script>

    </body>
    </html>
    """

    components.html(
        player_html,
        height=120,
        scrolling=False,
    )
