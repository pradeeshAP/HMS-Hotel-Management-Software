import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from rec import rec

rec({
    114: ('CF', '/purchase-setup/prs-01-vendor-master/ → Add vendor / Pending approval',
          'The vendor form now ends with “Submit for approval”; the row shows Pending approval, then “Finance approved · GM to approve”, then Approved. Functionality: the backend must block the vendor on RFQs and POs until both approvals are recorded.'),
    115: ('C', 'Sidebar → Purchase → Vendors (opens PRS-01)',
          'Vendor Master is now in the Purchase menu; the Setup item “Purchase Setup” opens the categories and the approval matrix.'),
    116: ('CF', '/purchase-setup/prs-01-vendor-master/ → Add vendor → Items and rates; /purchase/pr-05-quotations-and-comparison/ → Vendor for each item',
          'The vendor form lists item category, item, unit, rate and valid-from for several items; PR-05 has “Vendor for each item” (different vendors per item, lowest pre-selected) and “Edit quotation rates” which goes for approval. Functionality: price comparison by item and the rate-change approval are done by the backend.'),
    117: ('C', '/purchase-setup/prs-04-purchase-rules/ removed',
          'Purchase Rules screen and its tab removed; the links now lead to the Approval Matrix (PRS-03).'),
    119: ('CF', '/purchase/pr-06-purchase-orders/, /purchase/pr-07-purchase-order/ → approval path',
          'Banner and approval path say every PO is approved by Finance first and then the General Manager. Functionality: the routing is done by the backend.'),
    120: ('CF', '/purchase/pr-03-purchase-requisition/ → Store; name in all screens',
          '“Purchase Requisition” is now “Material Requisition” everywhere; a Store select (General Store / Food Store) sits next to Required by. Functionality: the list of stores comes from Stores Setup.'),
    121: ('CF', '/purchase/pr-04-my-approvals/, /purchase-setup/prs-03-approval-matrix/',
          'Banner: only Finance and the General Manager see the approvals; Finance first, the final approval to the GM. Functionality: visibility by role is enforced by the backend.'),
    122: ('CF', '/purchase/pr-05-quotations-and-comparison/ → Quotation PDF',
          'PDF attach box with vendor choice and a recorded list (file name, vendor, size, person, time). Functionality: storing the file is done by the backend.'),
    123: ('C', '/purchase/pr-03-purchase-requisition/ → Type and items hint',
          'Hint explains items not in the list, locations with no stock (non-stock / direct) and direct service; flow strip on PR-02, PR-03 and PR-06.'),
    124: ('CF', '/purchase/pr-04-my-approvals/ → Approve pop-up',
          'Approve now opens a pop-up where a reason is required; reject and send back also need a reason (now labelled Reason). Functionality: the reason is kept in the history by the backend.'),
    125: ('C', '/purchase/pr-09-service-billing/ removed', 'Service Billing screen removed; links lead to Purchase Orders.'),
    128: ('CF', '/purchase/pr-04-my-approvals/', 'Same as item 121: the approval list is for Finance and the GM only. Functionality: role rule in the backend.'),
    129: ('C', '/purchase/pr-03-… and PR-06 flow banner', 'Flow Material Requisition → Purchase Order → Purchase Receiving → Issue shown on the requisition, the requisition list and the PO list.'),
    130: ('C', '/stores-and-inventory/st-02-material-requisitions/ → flow banner; “Send to Purchase”',
          'Banner: availability check, direct issue when in stock, otherwise Purchase Order → Receiving → stock update → Issue; “Convert to PR” is now “Send to Purchase”.'),
    131: ('CF', '/stores-and-inventory/ → ST-01, ST-03, ST-06 flow banners',
          'Store set-up and purchase flow explained on the Stores dashboard, the receiving screen and the stock screen, with links to Stores Setup. Functionality: opening stock, automatic stock and value update are done by the backend.'),
})
