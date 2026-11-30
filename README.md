# Blip Atlantic

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Status: In Progress](https://img.shields.io/badge/status-in%20progress-yellow)

Two homemade devices in two different homes. Flip the switch on one and the LED on the other lights up, over the internet. It works both ways.

Each device is a custom board built from scratch around a bare metal microcontroller. It talks to a small Python server at its home, and the two home servers reach each other through an encrypted Tailscale tunnel.

*Photos of the boards coming once they exist.*

## How it works:

```mermaid
flowchart LR
    subgraph homeA["Home A"]
        DA["Device A<br/>switch + LED"] <-->|TCP over Wi-Fi| SA["Local server A"]
    end
    subgraph homeB["Home B"]
        SB["Local server B"] <-->|TCP over Wi-Fi| DB["Device B<br/>switch + LED"]
    end
    SA <-->|TCP over Tailscale| SB
```

1. Someone flips the switch on Device A.
2. Device A sends the new switch state to its local server over Wi-Fi.
3. Server A passes the message across the internet to Server B through Tailscale.
4. Server B tells Device B to turn its LED on or off.
5. The same thing happens in reverse when Device B's switch is flipped.

## Who's building what:

| Part | Who | What it involves |
|---|---|---|
| Hardware and firmware | [NarvaProduct](https://github.com/NarvaProduct) | Designing the board around the MCU from scratch and writing the firmware in bare metal C, no Arduino IDE |
| Server and networking | [freenjps](https://github.com/freenjps) | Python software for the device to server link and the server to server link, over TCP and Tailscale |

## Roadmap

Halves built at the same time, then bring them together.

### Hardware and firmware
1. Choose the MCU and Wi-Fi module
2. Get the MCU running bare metal (blink an LED)
3. Read the switch
4. Talk to the Wi-Fi module
5. Design the circuit and board in KiCad
6. Build two boards

### Server and networking
1. Build a local server that talks to one device at home
2. Link the two home servers over Tailscale

### Bringing it together
1. Connect a real board to its local server
2. Run the full loop: switch in one home, LED in the other

## Repo layout

```
docs/       diagrams and notes
firmware/   bare metal C for the boards
hardware/   KiCad schematic and PCB files
server/     Python server software
```

## Built with AI as a tutor

We're using this project to learn embedded systems, networking, and Python. Claude is our tutor, not our code generator. It explains concepts and reviews our work, but the code in this repo is written by us. The rules it follows are in [CLAUDE.md](CLAUDE.md).

## License

MIT, see [LICENSE](LICENSE).
