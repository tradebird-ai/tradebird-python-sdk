# Tradebird Python SDK

Integrate Tradebird into a Python app or script. Search published suppliers and products, or work with your company’s agents, conversations, and other records with an authorized credential. The SDK includes synchronous and asynchronous clients and typed request and response models.

## Install

Requires Python 3.12 or newer.

```sh
python -m pip install tradebird-sdk
```

## Make your first request

Use the public client to check the API connection without credentials.

```python
from tradebird_sdk import PublicClient

with PublicClient(base_url="https://api.tradebird.ai") as tradebird:
    print(tradebird.marketplace.get_health().status)
```

For private company operations, create an authorized API key in Tradebird and store it in your environment.

```python
import os

from tradebird_sdk import Client

with Client(
    base_url="https://api.tradebird.ai",
    api_key=os.environ["TRADEBIRD_API_KEY"],
) as tradebird:
    print(tradebird.access.get().company_name)
```

Your credential determines the company and permitted actions. See the [Tradebird developer docs](https://tradebird.ai/en/docs) for permissions, examples, and the API reference. See [the webhook receiver example](examples/webhook-receiver) for receiving signed events.

## Build from source

```sh
python -m pip install .
```

For help, [contact Tradebird](https://tradebird.ai/en/contact).
