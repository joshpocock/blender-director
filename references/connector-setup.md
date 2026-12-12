# Connecting Claude to Blender

You need Blender 5.1 or newer (free, blender.org) and the free MCP add-on from the Blender extensions
site, which lets Claude control a running Blender.

In Blender
1. Edit > Preferences > Get Extensions, search "MCP", install it. Then Add-ons, make sure it is ticked.
2. Edit > Preferences > System > Network: tick **Allow Online Access**. Without it, "Start MCP Bridge Server"
   fails with "Online access must be enabled in the system preferences".
3. Back in Add-ons > MCP: press **Start MCP Bridge Server** (port 9876 by default). Tick Auto Start so it
   comes back next time. The panel should no longer say "Server is stopped".

In Claude
4. Add the add-on's MCP server to Claude, following the add-on's own page (in the Claude app it is a
   connector; in Claude Code it is an MCP server entry). If it was added before Blender was running,
   reconnect it.
5. Test: ask Claude "what's in my Blender scene?". A fresh file answers: a cube, a light, a camera.

No connector? Headless route
- Write the scene script to a file, then run
  `blender -b --python-expr "exec(open('kit/toybox.py').read()); exec(open('my_scene.py').read()); render_all('frames')"`.
- Same result, but Claude can't watch the window. Look at the check frames on disk instead.
