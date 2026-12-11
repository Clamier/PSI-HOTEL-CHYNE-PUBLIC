# MCP tools

The meaning columns reproduce descriptions from the schemas where provided.

## `get_hotel_info`

**Hotel information**

Returns the hotel's services, its rooms with their prices per 24 hours in CZK, the dog size classes, the season rule and surcharges, contact details and links to the inquiry form, price list and terms. Read only; nothing is reserved.

Annotations are `readOnlyHint: true`, `destructiveHint: false`, and `openWorldHint: false`.

### Parameters

This tool accepts an empty object.

### Output

| Field | Type | Meaning |
| --- | --- | --- |
| `name` | string | |
| `address` | string | |
| `phone` | string | |
| `email` | string | |
| `whatsapp` | string | |
| `facebook` | string | |
| `instagram` | string | |
| `currency` | string (`CZK`) | |
| `services` | array of objects | |
| `rooms` | array of objects | |
| `dogSizes` | array of objects | |
| `season` | object | The season runs from fromMonthDay to toMonthDay inclusive, across the turn of the year. |
| `heatSurchargeCzkPerDogPerDay` | number | |
| `padCzk` | number | Price of one pad for a bitch in heat, in CZK. |
| `padsPerDayMin` | number | Fewest pads a bitch in heat needs per day. |
| `padsPerDayMax` | number | Most pads a bitch in heat needs per day. |
| `links` | object | |

## `check_availability`

**Check availability**

Tells which days of a date range are full or closed for a service. Days that are not listed in fullDays are free. occupancy is a rough level (low, medium or high) or null. For the one-hour meeting, takenHours lists the start hours that are taken. notOffered lists the rooms, or the whole service, that the hotel does not sell for these dates, this number of dogs or a dog aggressive to other dogs; never offer them, not even on free days. The answer carries a link to the prefilled non-binding inquiry form. Read only; nothing is reserved.

Annotations are `readOnlyHint: true`, `destructiveHint: false`, and `openWorldHint: false`.

### Parameters

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `service` | string | No | `stay`, `daycare`, `meeting` | Service; omitted means stay. |
| `variant` | string | No | `classic`, `premium`, `suite`, `vip` | Room variant. |
| `from` | string | Yes | | First day, YYYY-MM-DD. |
| `to` | string | Yes | | Last day, YYYY-MM-DD. |
| `dogs` | integer | No | | Number of dogs; omitted means one. |
| `sizes` | array of strings | No | Each item is `small`, `medium`, `large`, `giant`, or `""`. | Size of each dog, in order; an empty item means unknown. |
| `bite` | array of strings | No | Each item is `no`, `yes`, or `""`. | Whether each dog has ever been aggressive to other dogs, in order, as the person said; an empty item means unanswered. A stay for a dog with yes is VIP only. |

### Output

| Field | Type | Meaning |
| --- | --- | --- |
| `fullDays` | array of strings | |
| `occupancy` | string (`low`, `medium`, `high`) or null | |
| `takenHours` | array of strings | |
| `notOffered` | array of objects | Rooms, or the whole service, that the hotel does not sell for these dates, this number of dogs or a dog aggressive to other dogs, each with the reason; term names the term of a terms question. |
| `inquiry` | string | |

## `get_price_quote`

**Get an indicative price quote**

Gives an indicative price per room (a range from czk to czkMax) for dates, a number of dogs and, when known, the size, heat answer and aggression-to-dogs answer of each dog, together with the availability of the same dates. Ask the person for sizes and heat answers; the missing list says what is still unanswered. The price is indicative and the hotel confirms the final price. Read only; nothing is reserved. Heat means a female dog in season (oestrus, Czech: hárání), never the weather.

Annotations are `readOnlyHint: true`, `destructiveHint: false`, and `openWorldHint: false`.

### Parameters

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `service` | string | No | `stay`, `daycare`, `meeting` | Service; omitted means stay. |
| `variant` | string | No | `classic`, `premium`, `suite`, `vip` | Room variant. |
| `from` | string | Yes | | First day, YYYY-MM-DD. |
| `to` | string | Yes | | Last day, YYYY-MM-DD. |
| `dogs` | integer | No | | Number of dogs; omitted means one. |
| `sizes` | array of strings | No | Each item is `small`, `medium`, `large`, `giant`, or `""`. | Size of each dog, in order; an empty item means unknown. |
| `bite` | array of strings | No | Each item is `no`, `yes`, or `""`. | Whether each dog has ever been aggressive to other dogs, in order, as the person said; an empty item means unanswered. A stay for a dog with yes is VIP only. |
| `heat` | array of strings | No | Each item is `now`, `soon`, `no`, `male`, `unknown`, or `""`. | Heat answer of each dog, in order; an empty item means unanswered. Heat means a female dog in season (oestrus, Czech: hárání), never the weather. |

### Output

| Field | Type | Meaning |
| --- | --- | --- |
| `service` | string (`stay`, `daycare`, `meeting`) | |
| `from` | string | |
| `to` | string | |
| `dogs` | number | |
| `currency` | string (`CZK`) | |
| `indicative` | boolean (`true`) | |
| `quotes` | array of objects | |
| `notOffered` | array of objects | Rooms, or the whole service, that the hotel does not sell for these dates, this number of dogs or a dog aggressive to other dogs, each with the reason; term names the term of a terms question. Each item carries why, the reason in words; reason is its code. |
| `missing` | array of objects | Dogs whose size or heat answer was not given. Their unanswered answers count as the cheapest in czk and as the most expensive in czkMax; ask the person and ask again for a firmer range. Each item carries ask, the question to put to the person. |
| `deposit` | object or null | Present when the stay arrives more than one calendar month after today and at least one room is priced, so the hotel would ask for a deposit; rule says how the deposit changes cancellation. Null when no deposit is asked. |
| `availability` | object | |
| `inquiry` | string or null | |

### Fields in each `quotes[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `suite`, `vip`) or null | |
| `depositCzk` | number or null | Lowest deposit in CZK for this room if the hotel confirms the booking today, 30 % of czk (an unanswered size or heat answer counts as the cheapest one); null when no deposit is asked. See deposit.rule. |
| `depositCzkMax` | number or null | Highest deposit in CZK for this room if the hotel confirms the booking today: 30 % of the price with every unanswered size or heat answer at its most expensive value. Equal to depositCzk when no answer is missing; null when no deposit is asked. The hotel takes the deposit from the answers the customer gives. |
| `czk` | number | Lowest indicative price of the whole stay in CZK. An unanswered size or heat answer counts as the cheapest one. The price is a range from czk to czkMax; the hotel confirms the final price. |
| `czkMax` | number | Highest indicative price of the whole stay in CZK. An unanswered size or heat answer counts as the most expensive one. Equal to czk when range is false. |
| `range` | boolean | |
| `days` | number | |
| `unitCzk` | number | |
| `seasonCzk` | number | |
| `sizeCzk` | number | |
| `sizeCzkMax` | number | Size surcharge included in czkMax. An unanswered size counts as the most expensive one. |
| `heatCzkMax` | number | Heat surcharge included in czkMax. Heat means a female dog in season (oestrus, Czech: hárání), never the weather. Panties and pads are not part of it; they are in heatSuppliesCzkMax. |
| `heatSuppliesCzkMax` | number | Panties and pads for a female dog in season, included in czkMax and not part of heatCzkMax. |
| `allInclusive` | boolean | |

## `send_inquiry`

**Send a non-binding inquiry**

Sends a non-binding inquiry to the hotel for the person you act for. It is not a booking and reserves nothing; the hotel answers by phone or e-mail. Call it only after the person approved a summary of the inquiry, and set confirmedByUser to true only then. The person's phone and e-mail are required. Temperament, biting and heat answers must come from the person. Ask whether they want the hotel's news e-mails and set newsletterOptOut to true when they do not. A refusal is an error that names the fields to fix or how long to wait.

**Do not call `send_inquiry` to test. It sends a real inquiry to the hotel.**

Annotations are `readOnlyHint: false`, `destructiveHint: false`, and `openWorldHint: false`.

### Parameters

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `confirmedByUser` | boolean | Yes | `true` | Must be true: the person asked for this inquiry to be sent and approved its content. |
| `name` | string | Yes | Up to 120 characters | |
| `phone` | string | Yes | Up to 40 characters | |
| `email` | string | Yes | Up to 4000 characters | |
| `service` | string | No | `stay`, `daycare`, `meeting` | Omitted means a stay. |
| `from` | string | Yes | Up to 4000 characters | First day, YYYY-MM-DD. |
| `to` | string | No | Up to 4000 characters | Last day, YYYY-MM-DD. Omitted for a single day. |
| `variant` | string | No | `classic`, `premium`, `suite`, `vip` | |
| `dogCount` | integer or string | Yes | Any integer or the string `more`. | The number of dogs, or "more" for more than the form offers. |
| `dogs` | array of objects | Yes | Up to 4 items | One entry per dog, in order. |
| `arrivalTime` | string | No | Up to 4000 characters | |
| `departureTime` | string | No | Up to 4000 characters | |
| `message` | string | No | Up to 4000 characters | |
| `language` | string | No | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | |
| `promoCode` | string | No | Up to 80 characters | |
| `newsletterOptOut` | boolean | No | `true`, `false` | True when the person does not want the hotel's news e-mails. Omitted or false leaves them subscribed. |

### Fields in each `dogs[]` item

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `name` | string | Yes | Up to 60 characters | |
| `breed` | string | Yes | Up to 80 characters | |
| `size` | string | No | `small`, `medium`, `large`, `giant` | |
| `sex` | string | No | `male`, `female` | |
| `heat` | string | No | `now`, `soon`, `no`, `male`, `unknown` | |
| `bite` | string | No | `no`, `yes` | |
| `biteDog` | string | No | `no`, `yes` | |

### Output

| Field | Type | Meaning |
| --- | --- | --- |
| `inquiryNumber` | number or null | |
| `repeated` | boolean | |
| `promo` | string (`applied`, `not_applied`, `not_requested`) | |
