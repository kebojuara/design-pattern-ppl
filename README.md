# Design Pattern: Observer

A small command-line Python program that demonstrates the **Observer design pattern** through a side-job service marketplace ("Sistem Kerja Sidejob", referred to as `AplikasiSKS` in the code). A service user and a service provider negotiate a price and manage an order, and both are automatically notified whenever the negotiation or order changes.

The program's prompts and identifiers are written in Indonesian.

## Features

- Observer pattern implementation: an `Observer` abstract base class and a `Subject` class that can add and remove observers and notify them.
- Role classes derived from `User`: `PenggunaJasa` (service user), `PenyediaJasa` (service provider) and `Admin`.
- Price negotiation (`Negosiasi`): the user submits offers, and the provider approves or rejects them. The latest offer becomes the agreed price.
- Order management (`Pemesanan`): create an order after a negotiation is agreed, confirm it as the provider, or cancel it with a reason.
- Timestamped notifications delivered to both parties and stored per user, viewable from the menu.
- Interactive text menu for driving the whole workflow.

## Tech stack

- Python 3, using only the standard library (`abc`, `datetime`). No third-party dependencies.

## Getting started

Prerequisite: Python 3 installed.

```bash
python main.py
```

The repository has no dependency manifest, so there is nothing to install.

## Usage

1. At start-up, enter the service user's name and email, the provider's name and email, and the service name and base price.
2. Choose from the menu:
   - `1` view the service
   - `2` submit a price offer
   - `3` approve the offer
   - `4` create an order (only after the negotiation is agreed)
   - `5` confirm the order
   - `6` cancel the order
   - `7` / `8` view notifications for the user / provider
   - `9` exit

Each action notifies both parties through the Observer mechanism.

Note: the program keeps all data in memory for a single session. It uses one fixed service, negotiation and order, and nothing is persisted. The `Admin` role is created, but the menu does not use it.

## Project structure

```
.
├── main.py     # All classes and the interactive menu
└── README.md
```
