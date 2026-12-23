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
| `manufacturer`, `model`, `part_number` | As the maker writes them |
| `category` | `router`, `switch`, `access-point`, `modem`, `computer`, `single-board-computer`, `kvm` (KVM over IP), `smart-home`, `audio-video`, `camera`, `printer-scanner`, `3d-printer`, `power` or `other` |
| `size_mm` | `width`, `depth`, `height`; `null` where unknown |
| `weight`, `weight_unit` | Without the power adapter; unit `g`, `kg`, `lb` or `oz` |
| `poe_budget_w` | PoE power for all ports together, in W |
| `interfaces`, `power-ports`, `power-outlets`, `console-ports`, `other-ports` | The ports, see below |
| `netbox` | Slug in the NetBox Device Type Library, or `null` |
| `views` | Per view: `title`, `roles`, `ports` in drawing order, `basis` (what it is drawn after), `accuracy` (see below), `estimated` (list) |
| `missing` | Ports or sides that no source shows. Do not guess them |
| `missing_sides` | Optional: the sides with ports among them that are not drawn at all, for example `["rear"]` |
| `notes` | Contradictions and open questions |
| `sources` | Per source: `what`, `url` (`null` with a `note` if there is none), `used_for`, `seen` (date) |

### Accuracy

| `accuracy` | Use it when |
|---|---|
| `reviewed` | A person compared outline, ports and labels with the real device and corrected what was off. Never set it after pictures alone |
| `exact` | Outline and ports follow measurements, the maker's drawing or a straight-on picture. Colours or a corner curve may be estimated |
| `partial` | Single measures or distances are uncertain; `estimated` says which |
| `approximate` | The distances are estimated, for example after a photo taken at an angle; `estimated` says so |

### Ports

The first four lists and their `name`, `label`, `type`, `description`, `poe_mode`, `poe_type`, `maximum_draw` and `power_port` are those of the [NetBox Device Type Library](https://github.com/netbox-community/devicetype-library); its types are in `tools/netbox-types.json`. NetBox has no list for USB, HDMI, audio, antennas and board headers and no field for speed or voltage, so these are additions:

| Field | Content |
|---|---|
| `other-ports` | Everything without a NetBox list. Types: `usb-a`, `usb-b`, `usb-c`, `hdmi`, `micro-hdmi`, `displayport`, `audio-3.5mm`, `sma`, `rp-sma`, `header`, `ffc`, `other` |
| `speed_mbps` | Highest speed in Mbit/s |
| `supply`, `voltage_min`, `voltage_max` | `ac` or `dc` and the range in V; the same value twice for a fixed voltage. Required for power ports and outlets |
| `amperage` | In A: what the supplied adapter delivers or the socket allows |
| `poe_draw_w` | Highest PoE draw in W |
| `connector` | The plug, where the type does not say it: `rj45`, `sfp+`, `lc-apc`, `barrel`, `4-pin` |
| `drawn` | `false` for what no view shows, such as Wi-Fi, a fixed cord or a port under `missing` |

- `name` is the port's name in the drawing. Each port is in exactly one list; a USB-C socket that powers the device is a power port.
- `maximum_draw` is the device's highest draw in W, not the adapter's rating. Put the rating into `description`.
- The attributes in the SVGs come from these lists. Never write a speed or voltage into `draw.py`.
- Leave out what no source gives. If sources disagree, use the better one and say so in `notes`.

## The website

`tools/website.py` writes a gallery and a page per device from the records and builds them with [Zensical](https://zensical.org); every push to `main` publishes the result. A new device needs nothing extra. For the German pages, add translations of new titles, notes and descriptions to `site/de.json`; without one, the English text is shown.

To see it locally, run `uv tool run --from zensical==0.0.62 python tools/website.py` and serve `_site/out` as `/homelab-devices/`.

## Sources

- Best: your own measurements and photos taken straight on.
- Never embed or trace a photo file into the SVG. Draw the shapes yourself.
- Leave out logos that are more than a plain word.
- Nothing about your own network: no host names, addresses, serial numbers or VLANs.
