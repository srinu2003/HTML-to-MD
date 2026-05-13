# XLSX Guide

## Merge Fields Syntax

You can select merge fields directly on the**DocuMake Templates**creation page using the**Merge Field Selector**button.

If you prefer to add merge fields manually, you can use Salesforce Standard Classic merge fields.
**Syntax:**{!ObjectApiName.FieldApiName}
**Example:**{!Opportunity.Amount}

You can include merge fields up to five levels.

**Note:**User must have read access for the merge fields.

---

## Date Fields Format

By default, date fields are displayed in the user's locale format.

If you want to customize the format of date fields, you can use your preferred format by following the syntax below:
**Syntax:**{!ObjectApiName.FieldApiName @ format}
**Example:**{!Opportunity.CloseDate @ dd-mm-yyyy}

All Salesforce standard formats are supported for use.

If you want to use the current date by adding**{!Today()}**
You can also format the current date by following below syntax.
**Syntax:**{!Today() @ dd-mm-yyyy}

---

## DateTime Fields Format

By default, date time fields are displayed in the user's locale format.

If you want to customize the format of date time fields, you can use your preferred format by following the syntax below:
**Syntax:**{!ObjectApiName.FieldApiName @ format}
**Example:**{!Opportunity.CreatedDate @ dd-MMM-yyyy hh:mm:ss}

All Salesforce standard formats are supported for use.

If you want to use the current datetime by adding**{!Now()}**
You can also format the current datetime by following below syntax.
**Syntax:**{!Now() @ dd-mm-yyyy hh:mm:ss a}

---

## Currency Fields Format

By default, currency fields show the currency symbol based on the user’s locale settings, and the number of decimal places is determined by the current merge field’s configuration.

To customize the format of currency fields, including the number of decimal places and the currency symbol, you can apply your preferred format using the syntax below:
**Syntax:**{!ObjectApiName.FieldApiName @ Currency Symbol + Format}
**Example:**{!Opportunity.Amount @0.00$} or {!Opportunity.Amount @$0.00}

The currency symbol can be positioned either before or after the specified format.

---

## Percent Fields Format

By default, the number of decimal places of the percentage field is determined by the current merge field’s configuration.

To customize the format of percent fields, by changing the number of decimal places, you can apply your preferred format using the syntax below:
**Syntax:**{!ObjectApiName.FieldApiName @ format Symbol}
**Example:**{!Opportunity.Probabiity @ 0.00%}

---

## Phone Field Format(including custom formula)

By default, phone numbers are displayed without any specific format.

To customize how phone fields appear, you can define your own format using the syntax below:
**Syntax:**{!ObjectApiName.FieldApiName @ format}
**Example:**{!Opportunity.Account.Phone @ (xxx) xxx-xxxx}

---

## Fax Field Format(including custom formula)

By default, Fax fields are displayed without any specific format.

To customize how fax fields appear, you can define your own format using the syntax below:
**Syntax:**{!ObjectApiName.FieldApiName @ format}
**Example:**{!Opportunity.Account.Fax @ xxx-xxx-xxxx}

You can display the related list data of a selected object by defining child relationships while creating DocuMake Templates.
You can display child relationship data in three formats by filtering the data.

1. Row Data.
2. Column Data.
3. Group Data.
You can filter child records by applying conditions, and you can also sort and limit the number of records to be displayed.
**Note:**You can include merge fields only up to three levels for child relationships.

---

## Row Data

To use row data tables, insert {!RowTableNumber_Row_Start_parentFieldApiName} at the beginning of the tableand {!RowTableNumber_Row_End_parentFieldApiName} at the end of table.
This will display all the child records in a single table, using the specified headers with the child records as corresponding data rows.

**Example:**

| {!1_Row_Start_OpportunityId} Opportunity Product Name | Unit Price | Quantity |
| --- | --- | --- |
| {!OpportunityLineItem.product2.name} | {!OpportunityLineItem.unitprice} | {!OpportunityLineItem.quantity}{!1_Row_End_OpportunityId} |

---

## Column Data

To display column data in tables, add {!ColumnTableNumber_Table_Start_parentFieldApiName} at the start of the tableand {!ColumnTableNumber_Table_End_parentFieldApiName} at the end of table.
This will present each child record in a single table, with the field names shown in the left column and the corresponding record data in the right column.

**Example:**

| {!1_Table_Start_OpportunityId} Opportunity Product Name | {!OpportunityLineItem.product2.name} |
| --- | --- |
| Unit Price | {!OpportunityLineItem.unitprice} |
| Quantity | {!OpportunityLineItem.quantity}{!1_Table_End_OpportunityId} |

---

## Group Data

You can group data by adding {!GroupTableNumber_Group_Start_parentFieldApiName} at the beginning of the tableand {!GroupTableNumber_Group_End_parentFieldApiName} at the end of tableby specify the grouping factor.
This will organize the data based on the defined grouping factor, displaying each group in a separate table.

**Example:**

| {!1_Group_Start_OpportunityId} Opportunity Product Name | Unit Price | Quantity |
| --- | --- | --- |
| {!OpportunityLineItem.product2.name} | {!OpportunityLineItem.unitprice} | {!OpportunityLineItem.quantity}{!1_Group_End_OpportunityId} |

---

## Aggregate Calculations

To calculate and display aggregate values (such as**SUM, AVG, MIN, MAX,**and**COUNT**) at the end of a row/group data table column, include the following syntax as the final row of the table.

**### SUM:**

| {!Row_Summary} | {!SUM(fieldApiName)} | {!SUM(fieldApiName)} |
| --- | --- | --- |

**#### AVERAGE:**

| {!Row_Summary} | {!AVG(fieldApiName)} | {!AVG(fieldApiName)} |
| --- | --- | --- |

**### MINIMUM:**

| {!Row_Summary} | {!MIN(fieldApiName)} | {!MIN(fieldApiName)} |
| --- | --- | --- |

**### MAXIMUM:**

| {!Row_Summary} | {!MAX(fieldApiName)} | {!MAX(fieldApiName)} |
| --- | --- | --- |

**### COUNT:**

| {!Row_Summary} | {!COUNT(fieldApiName)} | {!COUNT(fieldApiName)} |
| --- | --- | --- |

**### DISTINCT COUNT:**

| {!Row_Summary} | {!COUNT_DIST(fieldApiName)} | {!COUNT_DIST(fieldApiName)} |
| --- | --- | --- |

**### COMBINED AGGREGATES (All in one table):**

| {!Row_Summary} | {!SUM(fieldApiName)} | {!AVG(fieldApiName)} | {!MIN(fieldApiName)} | {!MAX(fieldApiName)} | {!COUNT(fieldApiName)} | {!COUNT_DIST(fieldApiName)} |
| --- | --- | --- | --- | --- | --- | --- |

You can combine any number of aggregate functions (SUM, AVG, MIN, MAX, COUNT, COUNT_DIST, etc.) in the same**Row_Summary**to display the aggregate results in one table row but each in seperate cell.
**Note:**You need to use row/group end syntax like {!1_Row_End_OpportunityId} in the last column cell of this row, if you are using Aggregate Calculations.

---

## Considerations

Each type i.e., row, column, and group — must begin with its own numbering sequence starting from 1.
For example, row data should be labeled as 1_, followed by subsequent numbers; column data should start with 1_ and continue sequentially; and group data should follow the same pattern.

You can create formulas directly within theExcel Fileand have them evaluated there.

You can create formula directly from the salesforce standard formula builder and simply insert your formula between the `<Formula> </Formula>` tags.

**Syntax:**`<Formula>Created Formula</Formula>`
**Example:**`<Formula> IF( CloseDate > TODAY() , TODAY() , CloseDate )<returnType>DATE @ dd-mm-yyyy</returnType></Formula>`

Any formula that is compatible with the Salesforce Formula Builder will function correctly in the document.

---

## Return Type & Formatting

For the data types other than STRING you need to specify the return type.

**Syntax:**`<Formula>{formula}<returnType>{returntype} @ {format}</returnType></Formula>`
**Example:**`<Formula>IF( Amount <= 200000, 200000, Amount)<returntype>CURRENCY @ 0.00$</returntype></Formula>`

You can use PERCENT, CURRENCY, DOUBLE, DECIMAL, NUMBER, BOOLEAN/CHECKBOX, DATE, DATETIME, PHONE, FAX, STRING/TEXT, INTEGER, TIME etc., as return type and format the values similar to merge fields formatting

Formatting is optional — you may either format the fields or use their actual values. If you want to format the field, you must include**@**after the return type.

**Note:**If the return type is TIME, you don’t need to specify a format — it will automatically use the**hh:mm a**format.

If the return type is**Date**and the value being returned is**Datetime**, use the**DATEVALUE**function to typecast it before returning.

**Example:**IF(Name <> "Test",DATEVALUE(CreatedDate), DATEVALUE(CreatedDate))

---

## Phone Field Format

By default, phone numbers are displayed without any specific format. Ex: 9876543210

To customize how phone fields appear, you can define your own format using the syntax below:
**Syntax:**`<Formula>{formula}<returntype>PHONE @ {format}</returntype></Formula>`
**Example:**`<Formula>IF (Amount <= 2000, '2K', Account.Phone)<returnType>PHONE @ (xxx)-xxx-xxxx</returnType></Formula>`

---

## Fax Field Format

By default, Fax fields are displayed without any specific format.

To customize how fax fields appear, you can define your own format using the syntax below:
**Syntax:**`<Formula>{formula}<returntype>FAX @ {format}</returntype></Formula>`
**Example:**`<Formula>IF (Amount <= 2000, '2K', Account.Fax)<returnType>FAX @ (xxx)-xxx-xxxx</returnType></Formula>`

- Merge fields can be included up to a maximum depth of five levels.

- Excel formulas will not function as expected. The file will display the pre-calculated values from Excel and will not recalculate after the document is merged and rebuilt.

---
