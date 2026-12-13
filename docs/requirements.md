# Requirements

## Description

For estimating how much an assembled product costs is currently needed, that we calculate together the costs of all it sub parts. Also this can change when multiple products of the same type will be selled, as suppliers offer price breaks for bigger quantities of bought items.

## Calculation Method

For calculation we will need the number of products to produce. Then recursively by going through the BOMs (Bill of Material) we have to add up in a dictionary all quantities of materials needed. However if a part has an internal price, than this price will be used instead those of the supplier or its sub components. Then we have to check how much of the quantity needed we have already in stock. If so we will use that for calculating a stock value price. For the rest we have to buy, we will use the lowest available supplier price break. If that is not available then it should use historical data if available. If that is also not available it should produce a MissingPriceError.

Note that here we make different assumptions about the data we have:
- We assume that the data of the price breaks is up to date. 

Other people might prefer the historical data. However I think it may be misleading, due to price changes over time.  
Therefore it might be good, if we add settings to let the user customize the calculation method according to what makes sense for him.

## User Interface

- An editable list of part items with quantities specified by the user
- A button to request a calculation
- A TreeTableView containing all parts and subparts. Their quantities, the quantities in stock, the quantities needed to be bought, the price per piece, from which supplier.
- A final view displaying the total amount of money needed for buying materials, the total value of stock items used and the sum of both.

Additional buttons for creating purchase and build orders would be nice. For that already plugins exist. As well as updating data with certain suppliers like digikey.


