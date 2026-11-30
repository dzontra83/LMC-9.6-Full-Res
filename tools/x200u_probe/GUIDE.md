# X200 Ultra camera probe — guide

Thanks for helping! This is a tiny test app (about 3 KB). It **does not take photos** and has no internet access.
It only reads the camera specifications that Android reports to apps, then saves them as a text file.
The file contains camera specs plus your phone's model and build number, nothing personal.

## Why there are 4 apps
vivo shows the full 50 MP / 200 MP camera resolution only to apps with certain package names (benchmark apps).
The same probe comes in four copies with different names, so we can see what each name is allowed to see:

| App name on the home screen | Package | Purpose |
|---|---|---|
| Probe FS1  | com.xsoftstudio.androtics | on vivo's "full size" list |
| Probe FS2  | com.feisu.cpujkds         | on vivo's "full size" list |
| Probe EXT  | com.finalwire.aida64      | on vivo's extra "full size" list |
| Probe CTRL | com.xenius.camprobe       | normal app, for comparison |

## Steps
1. If the real **AIDA64** app is installed, uninstall it first, or skip Probe EXT. They share a package name, so one blocks the other.
2. Install all four APKs. If Android warns about an unknown app, allow the install.
3. Open **Probe FS1**. Tap **Allow** when it asks for camera permission.
4. Wait a few seconds until text appears. The first line should read `Saved to Download/x200probe_com.xsoftstudio.androtics.txt`.
5. Do the same with **Probe FS2**, **Probe EXT** and **Probe CTRL**.
6. Send back the four `x200probe_*.txt` files from your **Download** folder.
7. Uninstall the four probe apps afterwards (optional).

If an app closes immediately or the text shows an error instead of "Saved to…", send a screenshot.
The text on screen is selectable, so you can also copy it and paste it into a message.
