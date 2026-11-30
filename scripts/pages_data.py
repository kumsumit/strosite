"""Content for the audience landing pages (/for/<slug>/).

Each page targets ONE search intent and ends in ONE call to action (the early-access form).
Rules: Stromule launches on
14 December 2026; never claim pricing, integrations, tax compliance, or features as available.
Practical guidance should stand on its own, so it helps whether or not the reader ever uses Stromule.
"""

PAGES = [
    {
        'slug': 'retail-shops',
        'name': 'Retail shops',
        'intent': 'billing and inventory software for retail shops',
        'title': 'Billing & Inventory Software for Retail Shops | Stromule',
        'description': 'How a retail shop can keep billing, stock and customer credit in one record, and how Stromule does it. Launching 14 December 2026.',
        'h1': 'Billing and inventory software for retail shops',
        'answer': ('A retail shop needs three records to agree: what was sold, what is left on the shelf and what customers still owe. '
                   'Stromule is business software built to update all three from a single bill. '
                   'It launches on 14 December 2026.'),
        'problems_h': 'Where retail shops lose time and money',
        'problems': [
            ('Stock that does not match the shelf', 'Sales are rung up in one place and stock is counted in another, so the two drift apart. The fix is a routine, not a tool: count fast-moving items weekly and compare them with your records.'),
            ('Credit that lives in a notebook', 'Regular customers buy on credit, but the balance sits in a khata or notebook, away from the bills. Every credit sale needs a date, an amount and a bill number so a disagreement can be settled in a minute.'),
            ('Slow counters at busy hours', 'Searching for item names and re-typing prices costs seconds on every bill. Clean item names, one price per item and a short list of top sellers make billing faster before any software is involved.'),
            ('Reordering by memory', 'An item is noticed only when the shelf is empty. A reorder level for your top 20 items removes most surprise stockouts.'),
        ],
        'design_h': 'How Stromule works for retail shops',
        'design': [
            'A sale recorded once is intended to update available stock, the customer’s account and the day’s report.',
            'Billing workflows, including quotations and returns, are included.',
            'Customer records with credit and outstanding balances are built as a ledger tied to each bill and payment.',
            'Inventory CSV import is included, so an existing item list can be prepared in Excel and brought across.',
            'Offline-first operation keeps the counter running through a lost connection.',
        ],
        'steps_h': 'Start improving your shop this week',
        'steps': [
            'List your top 20 items and write a reorder level next to each.',
            'Count those items every week on the same day, and note the difference from your records.',
            'Give every credit sale a date, amount and bill number, and total each customer’s balance every Sunday.',
            'Export or type your item list as a spreadsheet with one row per item; clean data makes any later move to software easier.',
        ],
        'faq': [
            ('What software does a retail shop need?', 'At minimum a shop needs billing, a stock record and a customer credit record that agree with each other. Software that links the three removes duplicate entry. Stromule does this.'),
            ('Can a small shop run on a spreadsheet instead?', 'Yes, for a small number of items and customers, if it is updated every day. Software becomes worthwhile when you have many items, more than one counter or location, or want each sale to reduce stock automatically.'),
            ('Will Stromule work without internet?', 'Stromule is designed to keep essential work moving without a connection and to synchronize when it returns. Cloud services and external payments need a connection.'),
            ('When can a retail shop start using Stromule?', 'Stromule launches on 14 December 2026. Registration is not open yet and pricing is unannounced. Leave your email to be told when early access opens.'),
        ],
        'guides': ['how-to-track-stock-in-a-small-shop', 'what-a-good-sales-bill-must-show', 'manage-customer-credit-udhaar-small-shop'],
    },
    {
        'slug': 'wholesalers',
        'name': 'Wholesalers',
        'intent': 'software for wholesalers: billing, stock and party ledgers',
        'title': 'Software for Wholesalers: Billing, Stock & Ledgers | Stromule',
        'description': 'How wholesalers can connect supplier purchases, bulk stock and customer dues, and how Stromule works for it. Launching 14 December 2026.',
        'h1': 'Billing, stock and party ledger software for wholesalers',
        'answer': ('A wholesaler’s money sits in two places: stock in the godown and dues from customers. '
                   'Stromule is business software built to tie purchases, stock and party ledgers to the same records. '
                   'It launches on 14 December 2026.'),
        'problems_h': 'Where wholesale businesses lose time and money',
        'problems': [
            ('Dues spread across many parties', 'With dozens of customers on credit, the question “who owes me what, and since when?” takes an afternoon. An ageing view, which groups dues by how long they are overdue, answers it in a minute.'),
            ('Supplier orders placed from memory', 'Orders by phone or message are easy to duplicate or forget. A written purchase order with item, quantity and expected date lets you check a delivery against what you asked for.'),
            ('Stock spread across godowns', 'When stock sits in several places, a transfer is often noted on paper and forgotten. Every movement between locations should be recorded when it happens.'),
            ('Bulk pricing that varies by customer', 'Different rates for different parties get misquoted. Keep the agreed rate with the party record, not in someone’s head.'),
        ],
        'design_h': 'How Stromule works for wholesalers',
        'design': [
            'Party ledgers for customers and suppliers are built from the bills and payments you record.',
            'Purchase orders are linked to supplier records.',
            'Multi-location inventory records every stock movement, so you can see where each item is held.',
            'Roles and permissions for staff mean that counter staff and owners see different things.',
            'Business Copilot can point out overdue balances and prepare reminders for your approval.',
        ],
        'steps_h': 'Tighten your wholesale records this week',
        'steps': [
            'List every customer with a balance and note the date of the oldest unpaid bill for each.',
            'Group dues into current, 30 days, 60 days and older, and contact the oldest group first.',
            'Write each supplier order down with quantity, rate and expected delivery date before you place it.',
            'Record every transfer between godowns the day it happens, with date and quantity.',
        ],
        'faq': [
            ('What is a party ledger?', 'A party ledger is the running account for one customer or supplier: what you sold or bought, what was paid and what is outstanding. Stromule is built to build each ledger from recorded bills and payments.'),
            ('How can a wholesaler track customer dues?', 'Keep one ledger per customer, record every bill and payment against it, and review dues by age each week. The oldest dues deserve attention first because they are the most likely to go unpaid.'),
            ('Does Stromule support multiple godowns?', 'Multi-location inventory is included. Public availability and end-to-end release readiness are not yet confirmed.'),
            ('Can I bring my existing item list into Stromule?', 'Yes. Save your records from Excel as CSV and import your inventory.'),
        ],
        'guides': ['how-to-read-a-customer-dues-ageing-report', 'plan-purchases-and-supplier-orders-without-overstocking', 'manage-customer-credit-udhaar-small-shop'],
    },
    {
        'slug': 'distributors',
        'name': 'Distributors',
        'intent': 'inventory and order software for distributors',
        'title': 'Inventory & Billing Software for Distributors | Stromule',
        'description': 'How distributors can keep stock, supplier orders and retailer credit in step, and how Stromule works for it. Launching 14 December 2026.',
        'h1': 'Inventory and billing software for distributors',
        'answer': ('A distributor buys from a few suppliers and sells to many retailers, so stock turns over fast and credit builds up quickly. '
                   'Stromule is business software built to keep stock, purchases and retailer accounts in one system. '
                   'It launches on 14 December 2026.'),
        'problems_h': 'Where distribution businesses lose time and money',
        'problems': [
            ('Fast stock turnover, slow records', 'When goods arrive and leave daily, a weekly stock sheet is already out of date. Record receipts and dispatches on the day, even if only in a simple log.'),
            ('Retailer credit that builds up', 'Many retailers on credit mean many small dues. Set a credit limit and a settlement day for each retailer and review them together.'),
            ('Expiry and batch problems', 'For goods with a shelf life, dispatch the oldest stock first and check expiry dates during every weekly count.'),
            ('Supplier schemes and returns', 'Returns and scheme adjustments are easy to lose between phone calls. Note each one against the supplier, with date and amount, when it is agreed.'),
        ],
        'design_h': 'How Stromule works for distributors',
        'design': [
            'Product catalogue, warehouse records and stock movements are kept together.',
            'Purchase orders are linked to supplier records.',
            'Customer ledgers showing credit and outstanding balances are built from recorded bills and payments.',
            'Returns are part of the billing workflow.',
        ],
        'steps_h': 'Improve your distribution records this week',
        'steps': [
            'Record every receipt and dispatch on the day, with date, item and quantity.',
            'Give each retailer a credit limit and a settlement day, and write them down.',
            'Check expiry dates for the oldest stock each week and dispatch it first.',
            'Keep supplier returns and scheme adjustments in one dated log per supplier.',
        ],
        'faq': [
            ('What software do distributors need?', 'Distributors need stock, purchase orders and retailer credit tracked together, because all three change with every delivery. Stromule connects them.'),
            ('How should a distributor manage retailer credit?', 'Set a limit and a settlement day for each retailer, record every bill and payment, and review dues by age. Raise limits only after a retailer settles on time.'),
            ('How does Stromule track distributor stock?', 'Stromule keeps a catalogue, warehouse records and stock movements together, linked to purchase orders and ledgers.'),
            ('When does Stromule launch?', 'Stromule launches on 14 December 2026. Registration is not open yet and pricing is unannounced.'),
        ],
        'guides': ['plan-purchases-and-supplier-orders-without-overstocking', 'how-to-read-a-customer-dues-ageing-report', 'how-to-track-stock-in-a-small-shop'],
    },
    {
        'slug': 'service-businesses',
        'name': 'Service businesses',
        'intent': 'billing and customer management software for service businesses',
        'title': 'Billing & Customer Software for Service Businesses | Stromule',
        'description': 'How workshops and service businesses can keep customer records, billing and staff roles together, and how Stromule works for it. Launches 14 Dec 2026.',
        'h1': 'Billing and customer management software for service businesses',
        'answer': ('A service business sells time and skill more than stock, so its records are about customers, jobs, payments and staff. '
                   'Stromule is business software built to keep customer records, billing and employee roles together. '
                   'It launches on 14 December 2026.'),
        'problems_h': 'Where service businesses lose time and money',
        'problems': [
            ('Work done but not billed', 'Small jobs are finished and forgotten before an invoice goes out. Write the bill when the job is completed, not at the end of the month.'),
            ('Customer history in people’s heads', 'When the owner is away, nobody knows what was promised or paid. Keep one record per customer with jobs, bills and payments.'),
            ('Advances and part payments', 'Advances and instalments are easy to lose track of. Record each payment against the job it belongs to.'),
            ('Staff attendance and responsibility', 'Paper registers hide patterns. Record attendance and leave in one place and decide who is allowed to see and change what.'),
        ],
        'design_h': 'How Stromule works for service businesses',
        'design': [
            'Customer records show transaction history and outstanding balances.',
            'Billing and quotation workflows are included.',
            'Employee records, attendance, leave and responsibilities, with roles and permissions, are included.',
            'Spare parts and materials can be tracked with inventory, which is also included.',
            'Appointment scheduling and job cards have not been confirmed.',
        ],
        'steps_h': 'Get your service records in order this week',
        'steps': [
            'Create one record per regular customer with their jobs, bills and payments.',
            'Issue a bill the day a job is completed and note any advance already paid.',
            'List who can give discounts or change a bill, and write that down.',
            'Keep attendance and leave in one register rather than several.',
        ],
        'faq': [
            ('What software does a service business need?', 'A service business needs customer records, billing, payment tracking and staff records that agree with each other. Stromule covers these.'),
            ('Can Stromule track spare parts and materials?', 'Yes. Inventory is part of Stromule, so parts and materials can be tracked alongside customers and bills.'),
            ('How do I track advance payments?', 'Record each advance against the customer and the job, and show it on the final bill so the balance is clear to both sides.'),
            ('When can I try Stromule?', 'Stromule launches on 14 December 2026. Registration is not open yet. Leave your email to be told when early access opens.'),
        ],
        'guides': ['what-a-good-sales-bill-must-show', 'a-15-minute-daily-closing-routine-for-a-small-shop', 'signs-your-shop-has-outgrown-spreadsheets'],
    },
    {
        'slug': 'manufacturers',
        'name': 'Small manufacturers',
        'intent': 'inventory and purchasing software for small manufacturers',
        'title': 'Inventory Software for Small Manufacturers | Stromule',
        'description': 'How small manufacturers can track materials, products and supplier orders in one system, and how Stromule works for it. Launches 14 Dec 2026.',
        'h1': 'Inventory and purchasing software for small manufacturers',
        'answer': ('A small manufacturer has to know what materials are on hand, what is being made and what to buy next. '
                   'Stromule is business software built to keep catalogue, locations, stock movements and supplier orders together. '
                   'It launches on 14 December 2026.'),
        'problems_h': 'Where small manufacturers lose time and money',
        'problems': [
            ('Running out of one input', 'One missing material can stop a whole batch. Set a reorder level for every critical input, based on lead time as well as usage.'),
            ('Materials in several places', 'Raw material, work in progress and finished goods often sit in different rooms. Record each movement between them.'),
            ('Supplier lead times ignored', 'Ordering when stock is already low guarantees a stoppage. Write each supplier’s usual lead time next to the item.'),
            ('Costs that nobody can see', 'Without purchase records tied to items, you cannot tell what a batch really cost. Keep purchase rates with the supplier record.'),
        ],
        'design_h': 'How Stromule works for small manufacturers',
        'design': [
            'A shared product catalogue and warehouse records, so materials and finished goods are kept together.',
            'Stock movements between locations are recorded.',
            'Purchase orders and supplier records are included.',
            'Team coordination uses employee records, roles and permissions.',
        ],
        'steps_h': 'Steady your production records this week',
        'steps': [
            'List your critical inputs with a reorder level and the supplier’s usual lead time.',
            'Record every movement between store, floor and finished goods, with date and quantity.',
            'Keep the rate you paid on each purchase with the supplier record.',
            'Count critical inputs weekly and investigate any gap from your records.',
        ],
        'faq': [
            ('What software does a small manufacturer need?', 'At least a record of materials and finished goods by location, supplier orders and stock movements. Stromule is built around these.'),
            ('How does Stromule track materials and finished goods?', 'Through a shared product catalogue and warehouse records, with every stock movement recorded.'),
            ('How do I set a reorder level for a raw material?', 'Multiply daily usage by the supplier’s lead time in days, then add a safety buffer for delays or demand spikes.'),
            ('When does Stromule launch?', 'Stromule launches on 14 December 2026. Registration is not open yet and pricing is unannounced.'),
        ],
        'guides': ['plan-purchases-and-supplier-orders-without-overstocking', 'how-to-track-stock-in-a-small-shop', 'signs-your-shop-has-outgrown-spreadsheets'],
    },
]
