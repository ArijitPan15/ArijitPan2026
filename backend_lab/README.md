# Backend practice lab

AI-assisted, runnable Python examples for learning backend engineering, algorithms and ML utility code. Each file is independent and includes executable doctests demonstrating normal and boundary cases. The examples are educational, not production-ready implementations.

## Run locally

Requires Python 3.10+ (Python 3.12 was used to verify the examples). No third-party packages are needed.

```bash
python -m doctest backend_lab/*.py
```

On Windows PowerShell, run all examples with:

```powershell
Get-ChildItem backend_lab/*.py | ForEach-Object { python -m doctest $_.FullName; if ($LASTEXITCODE) { throw "Doctest failed" } }
```

## Examples

- [pagination](pagination.py)
- [cursor pagination](cursor_pagination.py)
- [deduplication](deduplication.py)
- [batching](batching.py)
- [grouping](grouping.py)
- [frequency top k](frequency_top_k.py)
- [ttl cache](ttl_cache.py)
- [lru cache](lru_cache.py)
- [fixed window limit](fixed_window_limit.py)
- [sliding window limit](sliding_window_limit.py)
- [retry](retry.py)
- [money](money.py)
- [json validation](json_validation.py)
- [query validation](query_validation.py)
- [slug](slug.py)
- [sort records](sort_records.py)
- [record projection](record_projection.py)
- [patch merge](patch_merge.py)
- [csv import](csv_import.py)
- [ndjson](ndjson.py)
- [etag](etag.py)
- [time conversion](time_conversion.py)
- [duration](duration.py)
- [file checksum](file_checksum.py)
- [atomic write](atomic_write.py)
- [config boolean](config_boolean.py)
- [sqlite parameter binding](sqlite_parameter_binding.py)
- [sqlite transaction](sqlite_transaction.py)
- [sqlite upsert](sqlite_upsert.py)
- [optimistic lock](optimistic_lock.py)
- [idempotency](idempotency.py)
- [priority queue](priority_queue.py)
- [interval merge](interval_merge.py)
- [dependency order](dependency_order.py)
- [async concurrency](async_concurrency.py)
- [async timeout](async_timeout.py)
- [binary search](binary_search.py)
- [prefix sums](prefix_sums.py)
- [moving average](moving_average.py)
- [confusion metrics](confusion_metrics.py)
- [cosine similarity](cosine_similarity.py)
- [minmax scale](minmax_scale.py)

Some examples use single-process in-memory state; real distributed systems require persistent storage, concurrency controls and application-specific validation.
