"""Constants for the EnOcean integration."""

import logging

from homeassistant.const import Platform

DOMAIN = "enocean_ext"
DEVICE_DOMAIN = "enocean"
DATA_ENOCEAN = "enocean_ext"
ENOCEAN_DONGLE = "dongle"
CONF_DEVICE_PROFILES = "device_profiles"

ERROR_INVALID_DONGLE_PATH = "invalid_dongle_path"

SIGNAL_RECEIVE_MESSAGE = "enocean.receive_message"
SIGNAL_SEND_MESSAGE = "enocean.send_message"
SIGNAL_SENSOR_DETECTED = "enocean.sensor_detected"

LOGGER = logging.getLogger(__package__)

PLATFORMS = [
    Platform.BINARY_SENSOR,
    Platform.BUTTON,
    Platform.EVENT,
    Platform.LIGHT,
    Platform.NUMBER,
    Platform.SELECT,
    Platform.SENSOR,
    Platform.SWITCH,
]
