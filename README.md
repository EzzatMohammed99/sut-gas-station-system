# SUT Gas Station System

A Python console app that runs a full gas-station complex from one main menu: fuel, tire service, oil change, car wash, a supermarket and a coffee shop.

```
╔══════════════════════════════════════════════╗
║      🚀 SUT GASOLINE STATION SYSTEM 🚀       ║
╠══════════════════════════════════════════════╣
║  [1] ⛽ Gasoline Station (Fuel)              ║
║  [2] 🛞  Tire Service                         ║
║  [3] 🛢️  Oil Change Service                   ║
║  [4] 🚗 Car Wash Service                     ║
║  [5] 🛒 Supermarket                          ║
║  [6] ☕ Coffee Shop                          ║
║  [0] ❌ Exit System                          ║
╚══════════════════════════════════════════════╝
```

## Features

- **6 services**, each with its own menu and prices
- **Shopping cart** with a running total
- **Invoice and receipt** printed for every order
- **Payments:** cash with change, or a simulated Visa/MasterCard payment (no real payment is made)
- **Input checks:** wrong menu choices, letters instead of numbers, zero or negative quantities and empty carts are all handled
- **Discount:** 10% off when buying 4 tires or more
- **Shared code:** one payment function and one catalog menu are reused by every service

## How to run

You only need Python 3. No extra libraries.

```
python gas_station_system.py
```

## Author

**Ezzat Mohammed**, Cybersecurity Engineering student at Elsewedy University of Technology (SUTech)
[LinkedIn](https://www.linkedin.com/in/ezzat-mohammed-a51953401)
