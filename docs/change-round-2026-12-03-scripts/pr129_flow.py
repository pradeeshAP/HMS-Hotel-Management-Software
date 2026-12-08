"""Items 129, 130, 131: Material Requisition -> Purchase Order -> Purchase Receiving -> Issue; store check first; store setup flow."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr
from ui import svg


def banner(code, title, text, kind='info', icon='arrow-right'):
    return '<div class="fd-banner fd-banner--%s" data-code="%s">%s<div class="fd-banner__t"><strong>%s</strong>%s</div></div>' % (kind, code, svg(icon, 20), title, text)


def after_header(s, html):
    m = s.find('<main')
    k = s.find('</header>', m) + 9
    return s[:k] + '\n          ' + html + s[k:]


def put(P, code, title, text, repl=()):
    s = rd(P)
    if 'data-code="%s"' % code in s:
        return
    for a, b in repl:
        s = s.replace(a, b)
    s = after_header(s, banner(code, title, text))
    wr(P, s)
    print('ok', P)


put('stores-and-inventory/st-02-material-requisitions/index.html', 'ST-02-flow', 'How a Material Requisition is fulfilled',
    'Check store availability first. <b>In stock</b> → the store issues directly to the department (Issue, ST-04). <b>Not in stock</b> → “Send to Purchase” creates the Material Requisition for Purchase, then Purchase Order → Purchase Receiving (ST-03) → stock is updated → Issue to the department. '
    'The Materials Manager can use both ways.', repl=[('Convert to PR', 'Send to Purchase')])
put('stores-and-inventory/st-01-stores-dashboard/index.html', 'ST-01-flow', 'Store set-up and purchase flow',
    'Store Setup (<a class="fd-link" href="/stores-setup/sts-01-item-master/">items</a>, <a class="fd-link" href="/stores-setup/sts-02-categories-and-gl-mapping/">item categories</a>, <a class="fd-link" href="/stores-setup/sts-04-stores-and-sub-stores/">stores</a>) → Purchase Order → Receiving (ST-03) → '
    'stock quantity and stock value update → items are issued against a Material Requisition (ST-02). The first purchases create the opening stock; every later PO adds to the quantity and value, and every issue reduces them – the balances are always up to date.',
    repl=[('Convert to PR', 'Send to Purchase')])
put('stores-and-inventory/st-03-goods-received-note/index.html', 'ST-03-flow', 'Purchase Receiving updates the store stock',
    'Receiving against a Purchase Order adds the received quantity and its value to the stock of the store chosen on the requisition (General Store or Food Store). The first receipts of an item set its opening stock; stock value is recalculated after every receipt and every issue.')
put('stores-and-inventory/st-06-stock-on-hand/index.html', 'ST-06-flow', 'Stock balance and value',
    'Quantity and value rise with every Purchase Receiving (ST-03) and fall with every issue (ST-04). Items start at zero; the first purchases give the opening stock. Items, categories and stores are set up in Stores Setup (STS-01, STS-02, STS-04).')
put('purchase/pr-02-purchase-requisitions/index.html', 'PR-02-flow', 'Flow',
    'Material Requisition → Purchase Order → Purchase Receiving → Issue. The store checks its stock first – items in stock are issued directly (ST-02); only the shortfall comes here for purchase. A requisition can also be raised for items not in the list, for a location with no stock, or for direct service.')
put('purchase/pr-06-purchase-orders/index.html', 'PR-06-flow', 'Flow',
    'Material Requisition → Purchase Order → Purchase Receiving (ST-03) → Issue. A Purchase Order is created from the approved requisitions or from the quotation comparison and is approved by Finance and then the General Manager.')
