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


# ---------------------------------------------------------------------------------------------
# Feature pages (/features/<slug>/): one capability, one search intent. Optional 'table' =
# (caption, headers, rows). Only capabilities already stated on the homepage are described.
KIRANA = {
    'slug': 'kirana-stores',
    'name': 'Kirana stores',
    'intent': 'kirana shop management software',
    'title': 'Kirana Shop Management Software: Billing, Stock, Udhaar | Stromule',
    'description': 'How a kirana store can run billing, stock and udhaar from one record instead of a bill book, a stock register and a khata. Stromule launches 14 Dec 2026.',
    'h1': 'Kirana shop management software for billing, stock and udhaar',
    'answer': ('A kirana store runs on three books: the bill book, the stock register and the udhaar khata. '
               'Stromule is shop management software that keeps all three in one record, so a sale updates stock and the customer’s udhaar together. '
               'It launches on 14 December 2026.'),
    'problems_h': 'Where kirana stores lose time and money',
    'problems': [
        ('Udhaar that nobody can total quickly', 'Regular customers buy on credit and the balance lives in a khata, away from the bills. Note the date, amount and bill number for every udhaar entry, and total each customer every week.'),
        ('Hundreds of small items, few counted', 'With loose and packaged items, a full count is impractical. Count the fast movers weekly and the rest monthly, and set a reorder level for the top 20 items.'),
        ('Distributor orders from memory', 'Distributor salespeople visit on fixed days. Write the order, quantity and rate down before they leave, and check the delivery against it.'),
        ('Prices that change often', 'When supplier rates change, shelf and bill prices drift. Review the rates of your top items after every purchase.'),
    ],
    'design_h': 'How Stromule works for a kirana store',
    'design': [
        'One bill updates available stock, the customer’s ledger and the day’s report.',
        'Customer ledgers show udhaar and outstanding balances, built from each bill and payment.',
        'Purchase orders and supplier records keep distributor orders on paper trail.',
        'Inventory CSV import brings an existing item list across; save Excel records as CSV first.',
        'Offline-first operation keeps the counter running through a lost connection.',
    ],
    'steps_h': 'Tidy your kirana records this week',
    'steps': [
        'List your top 20 items with a reorder level for each.',
        'Write every udhaar entry with date, amount and bill number, and total each customer on Sunday.',
        'Write each distributor order down before the salesperson leaves.',
        'Keep your item list as one spreadsheet row per item, ready to import later.',
    ],
    'faq': [
        ('What is the best way to manage udhaar in a kirana store?', 'Record every credit sale with the date, amount and bill number, keep one running balance per customer, and review balances weekly. A limit per customer prevents any one balance from growing too large.'),
        ('Do kirana stores need billing software?', 'Not always. A bill book and a khata work for a few customers. Software helps when you have many items and customers, or want each sale to update stock and udhaar without a second entry.'),
        ('Will Stromule work without internet?', 'Stromule is designed to keep essential work moving without a connection and to synchronize when it returns. Cloud services and external payments need a connection.'),
        ('When can a kirana store start using Stromule?', 'Stromule launches on 14 December 2026. Registration is not open yet and pricing is unannounced. Leave your email to be told when early access opens.'),
    ],
    'guides': ['manage-customer-credit-udhaar-small-shop', 'how-to-track-stock-in-a-small-shop', 'a-15-minute-daily-closing-routine-for-a-small-shop'],
}

FEATURES = [
    {
        'slug': 'inventory-management',
        'name': 'Inventory management',
        'intent': 'inventory management software for small businesses',
        'title': 'Inventory Management Software for Small Business | Stromule',
        'description': 'What inventory management software does for a small business: catalogue, multi-location stock, movements and reorder levels, and how Stromule handles it.',
        'h1': 'Inventory management software for small businesses',
        'answer': ('Inventory management is keeping an accurate record of what you hold, where it is and when to reorder. '
                   'Stromule is business software whose inventory covers a product catalogue, warehouse and store records and recorded stock movements, linked to sales and purchases. '
                   'It launches on 14 December 2026.'),
        'problems_h': 'What goes wrong without inventory management',
        'problems': [
            ('Stockouts on busy days', 'A fast item runs out and customers buy elsewhere. A reorder level for each top item prevents most of this.'),
            ('Cash locked in slow stock', 'Goods that do not sell tie up money. Review items that did not move in a month before reordering them.'),
            ('Records that drift from the shelf', 'Sales, deliveries and breakage change stock every day. Without recorded movements, the count and the record diverge.'),
            ('No view across locations', 'Stock in a shop, godown and second branch is hard to see together. Recording each transfer gives one view.'),
        ],
        'table': ('Inventory terms in plain language', ['Term', 'What it means', 'Example'], [
            ['Reorder level', 'The stock quantity at which you place an order', 'Order when 32 packs remain'],
            ['Stock movement', 'Any change in quantity: sale, purchase, transfer, return, loss', '10 packs moved from godown to shop'],
            ['Lead time', 'Days between ordering and delivery', 'Supplier takes 4 days'],
            ['Stock count', 'Physical counting compared with the record', 'Weekly count of top 20 items'],
        ]),
        'design_h': 'What Stromule’s inventory covers',
        'design': [
            'A product catalogue with one record per item.',
            'Warehouse and store records, so you can see where each item is held.',
            'Stock movements recorded as they happen.',
            'Purchase orders and supplier records linked to stock.',
            'Inventory CSV import; save Excel records as CSV first.',
        ],
        'steps_h': 'How to set up inventory management well',
        'steps': [
            'Give every item one clear name and one unit.',
            'Set a reorder level for your top 20 items, using sales per day times supplier lead time plus a buffer.',
            'Record every receipt, sale, transfer and loss with date and quantity.',
            'Count top items weekly and investigate gaps.',
        ],
        'faq': [
            ('What is inventory management?', 'Inventory management is tracking what stock you have, where it is and when to reorder, so you avoid both running out and overstocking.'),
            ('How do I calculate a reorder level?', 'Multiply average daily sales by the supplier’s lead time in days, then add a safety buffer for delays or busy weeks.'),
            ('Does Stromule support multiple locations?', 'Yes. Stromule keeps warehouse and store records and the stock movements between them.'),
            ('Can I import my existing stock list?', 'Yes. Save your Excel list as CSV and import your inventory.'),
        ],
        'guides': ['how-to-track-stock-in-a-small-shop', 'plan-purchases-and-supplier-orders-without-overstocking', 'signs-your-shop-has-outgrown-spreadsheets'],
    },
    {
        'slug': 'billing',
        'name': 'Billing and invoicing',
        'intent': 'shop billing software',
        'title': 'Shop Billing Software: Bills, Quotations, Returns | Stromule',
        'description': 'What shop billing software should do: fast bills, quotations, returns and a bill that also updates stock and customer accounts. How Stromule handles billing.',
        'h1': 'Shop billing software that updates stock and customer accounts',
        'answer': ('Shop billing software creates bills quickly and keeps them in step with stock and customer balances. '
                   'In Stromule, billing covers bills, quotations, sales records and returns, and one bill updates stock, the customer’s ledger and the day’s report. '
                   'It launches on 14 December 2026.'),
        'problems_h': 'Common billing problems in small businesses',
        'problems': [
            ('Slow counters', 'Searching names and retyping prices costs seconds on every bill. Clean item names and one price per item speed up billing.'),
            ('Bills that do not match stock', 'A bill that does not reduce stock leaves the record wrong. Link the two, or update stock the same day.'),
            ('Unclear credit bills', 'A credit bill must show total, amount paid and balance, or disputes follow.'),
            ('Messy returns', 'Returns recorded without the original bill number are hard to trace. Always write the return against its bill.'),
        ],
        'table': ('What a good bill shows', ['Part', 'Why it matters'], [
            ['Unique bill number', 'Finds any sale in seconds and shows gaps in the sequence'],
            ['Date', 'Settles disputes about credit and returns'],
            ['Item, quantity, rate', 'Matches the stock record'],
            ['Discount line', 'Shows how much was given away'],
            ['Total, paid, balance', 'Feeds the customer’s account without questions'],
        ]),
        'design_h': 'What Stromule’s billing covers',
        'design': [
            'Bills and sales records.',
            'Quotations that can become bills.',
            'Returns recorded against the original bill.',
            'Stock and the customer’s ledger updated by the same record.',
            'Tax rules differ by place; check what applies to your business with a qualified accountant.',
        ],
        'steps_h': 'How to improve billing today',
        'steps': [
            'Number every bill in one running sequence per counter.',
            'Use the same item names in bills and in your stock list.',
            'Show total, paid and balance on every credit bill.',
            'Check at closing that bill numbers are in sequence.',
        ],
        'faq': [
            ('What should a sales bill include?', 'Business name, a unique bill number, date, each item with quantity and rate, discounts, total, and how much was paid. Local tax rules may require more.'),
            ('What is the difference between a quotation and a bill?', 'A quotation is an offer of price before the sale. A bill records the sale that took place.'),
            ('Does Stromule handle returns?', 'Yes. Returns are part of Stromule’s billing and are recorded against the original bill.'),
            ('Does Stromule produce tax-compliant invoices?', 'Do not assume it. Tax and GST handling for launch has not been announced; confirm requirements with a qualified accountant.'),
        ],
        'guides': ['what-a-good-sales-bill-must-show', 'a-15-minute-daily-closing-routine-for-a-small-shop', 'signs-your-shop-has-outgrown-spreadsheets'],
    },
    {
        'slug': 'customer-credit',
        'name': 'Customer credit and udhaar',
        'intent': 'customer credit and udhaar management software',
        'title': 'Customer Credit & Udhaar Management Software | Stromule',
        'description': 'How to manage customer credit and udhaar: party ledgers, ageing of dues, limits and reminders, and how Stromule ties each balance to bills and payments.',
        'h1': 'Customer credit and udhaar management software',
        'answer': ('Customer credit management means recording what each customer owes, how long it has been owed and when it will be paid. '
                   'Stromule builds each customer ledger, called a party ledger, from the bills and payments you record, so balances are never a separate notebook. '
                   'It launches on 14 December 2026.'),
        'problems_h': 'Why customer credit goes wrong',
        'problems': [
            ('Balances in a notebook', 'A khata kept apart from bills drifts out of date and leads to disputes.'),
            ('No view of how old dues are', 'A total hides which amounts are months old. Group dues by age to see them.'),
            ('No limit per customer', 'One customer’s balance can grow past what the shop can afford. Set a limit near one to two weeks of purchases.'),
            ('Awkward reminders', 'A clear message with amount and bill dates, sent calmly, rarely offends.'),
        ],
        'table': ('Reading dues by age', ['Age of due', 'What to do'], [
            ['Current', 'Nothing yet; confirm the due date'],
            ['1-30 days', 'Friendly reminder with amount and bill dates'],
            ['31-60 days', 'Personal call and agree a date'],
            ['Over 60 days', 'Pause new credit until cleared'],
        ]),
        'design_h': 'What Stromule’s party ledgers cover',
        'design': [
            'A ledger per customer and supplier, built from bills and payments.',
            'Credit and outstanding balances shown with transaction history.',
            'Every balance traceable to the bill behind it.',
            'Business Copilot can point out overdue balances and prepare reminders for your approval.',
        ],
        'steps_h': 'How to manage credit well today',
        'steps': [
            'Record every credit sale with date, amount and bill number.',
            'Record every payment the day it arrives.',
            'Review dues by age each week and contact the oldest first.',
            'Set a credit limit per customer and raise it only after on-time payments.',
        ],
        'faq': [
            ('What is a party ledger?', 'A party ledger is the running account for one customer or supplier: what was sold or bought, what was paid and what is outstanding.'),
            ('How do I stop customers from owing too much?', 'Set a credit limit for each customer near what they buy in one or two weeks, review balances weekly and pause credit for old unpaid dues.'),
            ('What is udhaar?', 'Udhaar is credit given to a customer who pays later, usually recorded in a khata.'),
            ('When does Stromule launch?', 'Stromule launches on 14 December 2026. Registration is not open yet and pricing is unannounced.'),
        ],
        'guides': ['how-to-read-a-customer-dues-ageing-report', 'manage-customer-credit-udhaar-small-shop', 'what-a-good-sales-bill-must-show'],
    },
]
PAGES.insert(0, KIRANA)
