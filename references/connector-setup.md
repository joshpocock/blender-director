# Connecting Claude to Blender

Where it runs: Claude Code, either in the terminal or in the Code tab of the Claude desktop app. The skill's
install and scripts need Claude Code. It does not run in claude.ai in a browser.

You need three free things from Blender Lab (part of the Blender Foundation), all listed on its page
https://www.blender.org/lab/mcp-server/ (checked 2026-12-12):
- Blender 5.1 or newer (blender.org/download).
- The **MCP** add-on (by Blender Lab, version 1.0.3 on 2026-12-12). It runs inside Blender.
- The Blender MCP server. It runs next to Claude Code and passes Claude's requests to the add-on.

Blender Lab's own warning: the MCP server runs code written by the AI inside Blender with no guards. Use it with
files you can afford to lose.

In Blender
1. Install the add-on. On Blender Lab's page, either drag the "Drag and Drop into Blender" link into Blender
   twice (the first time adds the Blender Lab repository, the second installs the add-on), or download
   `mcp-1.0.3.zip` (https://projects.blender.org/lab/blender_mcp/releases) and in Blender go to
   Edit > Preferences > Get Extensions > the arrow menu at the top right > Install from Disk, and pick the zip.
   Then under Add-ons make sure **MCP** is ticked.
2. Edit > Preferences > System > Network: tick **Allow Online Access**. Without it, "Start MCP Bridge Server"
   fails with "Online access must be enabled in the system preferences".
3. Back in Add-ons > MCP: press **Start MCP Bridge Server** (port 9876 by default). Tick Auto Start so it
   comes back next time. The panel should no longer say "Server is stopped".

In Claude Code
These steps are from Blender Lab's setup page: https://projects.blender.org/lab/blender_mcp/wiki/Setup

4. You need git and uv. Missing either? Install them with the official commands (checked 2026-12-12):
   - uv (https://docs.astral.sh/uv/getting-started/installation/)
     Windows, in PowerShell:

         powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

     Mac or Linux, in the terminal:

         curl -LsSf https://astral.sh/uv/install.sh | sh

   - git (https://git-scm.com/install/windows, https://git-scm.com/install/mac, https://git-scm.com/install/linux)
     Windows: download Git for Windows from that page, or run

         winget install --id Git.Git -e --source winget

     Mac:

         xcode-select --install

   Close and reopen the terminal afterwards so it finds them.
5. Download the server. On Windows, in PowerShell:

       cd c:\
       git clone https://projects.blender.org/lab/blender_mcp.git

   On Mac or Linux, in the terminal:

       cd $HOME
       git clone https://projects.blender.org/lab/blender_mcp.git

6. Add it to Claude Code with Blender Lab's config. Paste the config into Claude Code and ask it to add the
   Blender MCP server. Windows:

       {"mcpServers": {"blender": {"command": "uv", "args": ["--directory", "C:\\blender_mcp\\mcp", "run", "blender-mcp"]}}}

   Mac or Linux. Replace <your home folder> with your own, for example /Users/yourname on a Mac or
   /home/yourname on Linux:

       {"mcpServers": {"blender": {"command": "uv", "args": ["--directory", "<your home folder>/blender_mcp/mcp", "run", "blender-mcp"]}}}

   Restart Claude Code, then type `/mcp` and check that "blender" shows as connected.
   If you added it before Blender was running, reconnect it.
7. Test: ask Claude "what's in my Blender scene?". A fresh file answers: a cube, a light, a camera.

No connector? Headless route
- Write the scene script to a file, then run
  `blender -b --python-expr "exec(open('kit/toybox.py').read()); exec(open('my_scene.py').read()); render_all('frames')"`.
- Same result, but Claude can't watch the window. Look at the check frames on disk instead.
