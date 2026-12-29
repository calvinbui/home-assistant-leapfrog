# LeapFrog Baby Care for Home Assistant

Control LeapFrog LF925HD cameras from Home Assistant. It needs the
[LeapFrog Baby Care RTSP bridge](https://github.com/calvinbui/leapfrog-baby-care-bridge)
with `LEAPFROG_CONTROL_TOKEN` set.

## Installation

Add this repository to the Home Assistant Marketplace (HACS before 2026.11) as a
custom integration and install it, or copy `custom_components/leapfrog_baby_care`
into the `custom_components` folder of your configuration. Restart Home Assistant, add **LeapFrog Baby
Care** under **Settings > Devices & services**, then enter the bridge's host, control
port and control token.

## Entities

Each camera gets:

| Entity | Controls |
|---|---|
| Camera | Live video and sound |
| Night light | On/off, colour, brightness and the rainbow, sun and ocean effects |
| Night light auto brightness | Let the camera set the brightness |
| Night light timer, Sound timer | Non-stop, 15, 30 or 60 minutes |
| Sound | Pick a melody or soothing sound, or turn it off |
| Sounds | The same as a media player, with volume (five steps) |
| Sleep profile | The camera's own mix of light and sound for sleep |
| Night vision | Colour or black and white |
| Parking mode | Turn the camera and microphone off |
| Temperature, Humidity | Room readings from the camera, updated about every 30 seconds |
| Parent viewer | Whether the parent viewer is connected to the camera, updated about every 30 seconds |
| Motion detection, Sound detection | Off, or low, medium or high sensitivity |
| Motion recording | Record motion to the app's event log. Needs motion detection |
| Temperature detection, Maximum temperature, Minimum temperature | The app's temperature alert |
| Camera LEDs | Turn the camera's status lights on or off |
| Video quality | Restarts that camera's video. The camera switches to 720p and refuses changes while the parent viewer is on. Video that starts then restarts at the chosen quality once the viewer is off |

Video stops while a camera is parked.

## Pan and tilt

The `leapfrog_baby_care.ptz` action pans and tilts a camera. For arrows on top of
the video that move while you hold them, use the
[WebRTC Camera card](https://github.com/AlexxIT/WebRTC):

```yaml
type: custom:webrtc-camera
entity: camera.leapfrog_camera_1
ptz:
  service: leapfrog_baby_care.ptz
  data_start_left: {entity_id: camera.leapfrog_camera_1, direction: left, hold: true}
  data_start_right: {entity_id: camera.leapfrog_camera_1, direction: right, hold: true}
  data_start_up: {entity_id: camera.leapfrog_camera_1, direction: up, hold: true}
  data_start_down: {entity_id: camera.leapfrog_camera_1, direction: down, hold: true}
  data_end_left: &stop {entity_id: camera.leapfrog_camera_1, direction: stop}
  data_end_right: *stop
  data_end_up: *stop
  data_end_down: *stop
```

A held move ends by itself after 10 seconds.

## Faster video

The card uses MSE for the camera's AAC audio, which adds about a second of delay.
To use WebRTC with sound, add an Opus track in the card's go2rtc and point the
card at that stream with `url: nursery` and `mode: webrtc,mse`:

```yaml
streams:
  nursery:
    - rtsp://<host>:8554/leapfrog_1
    - ffmpeg:nursery#audio=opus
```

## Tests

The tests run the integration against the bridge's control API and a simulated
camera. Clone the bridge next to this repository, or set `LEAPFROG_BRIDGE_REPO` to
its path.

```sh
pip install -r requirements_test.txt
pytest
```

## Credits

The icon in `custom_components/leapfrog_baby_care/brand` is the LeapFrog Baby Care
app's icon (`com.leapfrog.babycare.app`), with its corners rounded. The icon and the
LeapFrog name belong to LeapFrog and its owners. They are used only to identify the
cameras this works with, and aren't covered by this repository's licence.

Independent project, unaffiliated with LeapFrog, VTech or ThroughTek.
