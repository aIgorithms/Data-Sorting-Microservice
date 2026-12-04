# Data Sorting Microservice

This microservice takes a list of data and sorts it based on what the main program requests. It can sort data by alphabetical order, numbers, or dates.

## Running the Program

Make sure Python and Flask are installed

```bash
python3 Data_Sorting_Microservice.py
```

The microservice runs on port 5005.

## Example of a Request

The main program sends a POST request to `http://127.0.0.1:5005/sort`.

```json
{
    "data": [92, 85, 78, 88],
    "sort_type": "number",
    "order": "ascending"
}
```

## Response Example

The microservice returns the sorted data in JSON.

```json
{
    "sorted_data": [78, 85, 88, 92],
    "status": "success"
}
```

## Supported Sorts

- Alphabetical order
- Numbers
- Dates
- Ascending and descending order

