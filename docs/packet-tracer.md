# Install Cisco Packet Tracer

[Open Cisco's official download page](https://www.netacad.com/resources/lab-downloads)

1. Sign in to Cisco Networking Academy if prompted.
2. Download the latest stable Packet Tracer build that Cisco offers for your operating system. Avoid third-party mirrors and old version numbers from videos.
3. Check Cisco's system requirements. Run the Windows installer, open the macOS disk image, or install the package for a supported Linux distribution. For help, see [Cisco's official installation guide](https://www.netacad.com/skillsforall/files/Cisco_Packet_Tracer_Download_and_Installation_Instructions.pdf).
4. Open File → New and build a topology from the [curriculum and its lab assignments](../course/README.md). Save your work in a separate .pkt file. Use Cisco as the source for installers and updates.

## Use Packet Tracer with the grader

Packet Tracer tests network behavior. The grader checks saved configuration commands. Use both:

- Build the topology and run the show commands, pings, and access checks in the lab.
- Run `show running-config` on every device. Remove real passwords, keys, and user data before exporting.
- Save each configuration as a UTF-8 file named after the device, such as `R1.cfg`. Run `python3 -m ccna grade router-dual-stack submissions`. On Windows, replace `python3` with `py -3`.
- Keep show and ping output out of the configuration files. Attach the output separately as evidence for your instructor.

This repository does not contain Cisco installers, IOS images, or official graded PKA activities. Use the [downloadable starter activities](../labs/packet-tracer/README.md) for simulator practice, or build the text-based labs yourself. Command support varies by device model and simulator version.
