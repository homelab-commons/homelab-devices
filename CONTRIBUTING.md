# Adding a device

The scripts need Python 3.10 or newer and nothing else.

1. Create `devices/<slug>/` with the slug `<maker>-<model>` in lower case. If the [NetBox Device Type Library](https://github.com/netbox-community/devicetype-library) has the device, prefer its slug.
2. Write `draw.py`: one function per view that returns a `View`, and the dictionary `VIEWS`. The helpers are in `tools/shapes.py`; `devices/zyxel-gs1900-8hp/draw.py` is a good example.
3. Write `device.json` (fields below).
4. Run `python3 tools/build.py`, then `python3 tools/check.py`, and look at every new SVG.

Change the scripts, never the SVGs: the build overwrites them.

## Views

One side per file, seen straight on. `sheet` (all views of a device) is built automatically.

| Role | Rule |
|---|---|
| `ports` | **Required** for every side with ports, including USB, antennas, console and audio |
| `face` | Recommended: the side people recognise the device by. One view can be both `ports` and `face` |
| `side` | Optional: a side without ports |
| `mount` | Optional: how the device hangs or stands, for example on a wall |
| `variant` | Optional: another colour, with or without antennas |
| `icon` | Optional: strongly simplified for small sizes. The only role that is not to scale |

- Name views after the side: `front`, `rear`, `left`, `right`, `top`, `bottom`, as seen when the device stands in front of you. Variants add a suffix (`top-black`). Mounted views and icons are called what they show (`wall`, `icon`).
- A port is anything a cable or an antenna plugs into. Card slots, buttons and fixed cables are not ports. On a bare board, the headers count as ports.
- Not wanted: perspective or isometric views, and the inside of a device.

## Port names

- Use the name printed on the device in lower case (`wan`, `lan1`, `power`). Without one, use the kind (`usb-c`, `hdmi`), and `-left` and `-right` for equal ones side by side.
- The same port has the same name in every view.

## `device.json`

| Field | Content |
|---|---|
| `maker`, `model` | As the maker writes them |
| `size_mm` | `width`, `depth`, `height`; `null` where unknown |
| `netbox` | Slug in the NetBox Device Type Library, or `null` |
| `views` | Per view: `title`, `roles`, `ports` in drawing order, `basis` (what it is drawn after), `estimated` (list) |
| `missing` | Ports or sides that no source shows. Do not guess them |
| `notes` | Contradictions and open questions |
| `sources` | Per source: `what`, `url` (`null` with a `note` if there is none), `used_for`, `seen` (date) |

## Sources

- Best: your own measurements and photos taken straight on.
- Never embed or trace a photo file into the SVG. Draw the shapes yourself.
- Leave out logos that are more than a plain word.
- Nothing about your own network: no host names, addresses, serial numbers or VLANs.
