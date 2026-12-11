# Cookeo for Home Assistant

> [!WARNING]
> This integration is replaced by [Moulinex](https://github.com/piitaya/ha-moulinex) and is no longer maintained. Version 1.5.0 is the last one. See [Switching to Moulinex](#switching-to-moulinex).

Home Assistant integration for the Moulinex Cookeo multicookers and Companion cooking robots connected to Wi-Fi. It goes through the same cloud as the Moulinex app, so the appliance must already be set up in that app.

## Switching to Moulinex

Moulinex is a separate integration, so nothing is moved over on its own. It works with the same account and is available in HACS without adding a custom repository.

1. Go to **Settings → Devices & services**, select **Cookeo** and delete it.
2. Remove Cookeo from HACS and restart Home Assistant.
3. Install [Moulinex](https://github.com/piitaya/ha-moulinex#installation) and add it with the account you used for Cookeo.

The entities are created again. Their history is not kept, and the automations and dashboards that use them need to be updated. A few things changed:

- **Remaining time** and **Target temperature** no longer exist. **Cooking end** gives the time at which the program ends.
- **Cooking started**, **Estimated end**, **Step** and **Connection** are now called **Cooking start**, **Cooking end**, **Recipe step** and **Connectivity**.
- The sensors are unavailable while the appliance is turned off, instead of showing **Off**.
- The account is set up once and all its appliances are added, instead of one setup per appliance.

## Supported appliances

| Model | Tested |
| --- | --- |
| Cookeo Touch WiFi | ✓ |
| Cookeo Touch Pro WiFi | ✓ |
| Cookeo Touch Mini WiFi | |
| Cookeo Wi-Fi 8-in-1 | |
| Cookeo Wi-Fi 9-in-1 | |
| Cookeo Wi-Fi 10-in-1 | |
| Cookeo Infinity | |
| i-Companion Touch XL | |

The untested models use the same cloud and should work. Bluetooth-only models such as the Cookeo Connect are not supported, and neither are other SEB appliances such as the OptiGrill.

## Entities

Each appliance gets a device with these entities:

| Entity | Description |
| --- | --- |
| State | Cooking phase: ready, preheating, cooking, keep warm, done… |
| Mode | Manual, program, recipe or ingredient cooking |
| Program | Program in use, such as pressure cooking or simmer |
| Progress | Percentage while preheating or releasing pressure |
| Remaining time | Time left in the program |
| Cooking started | When the program started |
| Estimated end | When the program should end |
| Target temperature | Temperature set by the program, when it has one |
| Recipe | Title of the recipe in progress |
| Step | Current step of the recipe |
| Connection | Whether the appliance is connected to the cloud (diagnostic) |

The firmware version is shown on the device page.

## Installation

With HACS:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=piitaya&repository=ha-cookeo&category=integration)

Then restart Home Assistant and add the integration:

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=cookeo)

To install it manually, copy `custom_components/cookeo/` into the `custom_components` folder of your Home Assistant configuration, restart, then go to **Settings → Devices & services → Add integration** and search for Cookeo.

## Setup

Pick the region of your Moulinex account, then enter the email and password you use in the Moulinex app. Home Assistant logs in once and keeps only a login token, which it renews on its own. The password is not stored.

When the account has several appliances, setup asks which one to add. Run it again to add the others.

If the token stops working, after a password change for example, remove the integration and add it again.

## Limitations

The integration is read-only. The cloud offers no way to control the appliance, so programs can only be started or stopped on the appliance itself.

## Development

`scripts/debug.py` connects to your account without Home Assistant and shows the live state of the appliance in the terminal, with a log of every value that changes. Like the Moulinex app, the only thing it sends is a request for the current state.

```bash
uv venv
uv pip install -r requirements_dev.txt
.venv/bin/python scripts/debug.py
```

It logs in with `COOKEO_EMAIL` and `COOKEO_PASSWORD` from a `.env` file at the root of the repo, or asks for them, then saves the login token in `.env` for the next runs.

## License

[MIT](LICENSE)

## Disclaimer

This integration is not affiliated with Moulinex, Tefal or Groupe SEB. It relies on an undocumented cloud API that can change at any time.
