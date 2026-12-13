# J473 Wi-Fi coverage after the saved reboot

On Linux a83e69cc592b, the radio was enabled and the wireless interface was disconnected. NetworkManager listed zero Wi-Fi profiles. Ethernet carried the default route. This was a read-only inventory with no profile or link changes. The same saved boot passed before and after with SELinux enforcing, no failed units, boot success and an empty next entry.

The [9d743761 trial](20261213-edge-c12131102-9d743761.md) also had no wireless association. A connected trial still needs the isolated access point. These observations leave the existing Wi-Fi functionality rating unchanged.
