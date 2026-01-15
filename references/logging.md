# Multi-Level Verbosity Logging

The CLI supports progressive verbosity levels for debugging and troubleshooting. All logs output to stderr, keeping stdout clean for data piping.

## Logging Levels

| Flag | Level | Output | Use Case |
|------|-------|--------|----------|
| (none) | WARNING | Errors and warnings only | Production, quiet mode |
| `-v` | INFO | + High-level operations | Normal debugging |
| `-vv` | DEBUG | + Detailed info, full tracebacks | Development, troubleshooting |
| `-vvv` | TRACE | + Library internals | Deep debugging |

## Examples

```bash
# Quiet mode - only errors and warnings
paste-image-to-file-tool

# INFO - see high-level operations
paste-image-to-file-tool -v
# Output:
# [INFO] Starting paste watcher in /Users/you/screenshots

# DEBUG - see detailed information
paste-image-to-file-tool -vv
# Output:
# [INFO] Starting paste watcher in /Users/you/screenshots
# [DEBUG] Initial clipboard has image, hash: abc123
# [DEBUG] Saved image to /Users/you/screenshots/1.png

# TRACE - see library internals (configure in logging_config.py)
paste-image-to-file-tool -vvv
```

## File Logging

Enable file logging via environment variable:

```bash
export LOG_FILE=/var/log/paste-image-to-file-tool.log
paste-image-to-file-tool -v
```

Features:
- Rotating file handler (10MB max, 5 backups)
- Creates parent directories automatically
- Includes timestamps in log format
- Custom format via `LOG_FORMAT` env var

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `LOG_FILE` | (none) | Path to log file (enables file logging) |
| `LOG_FORMAT` | (default) | Custom log format string |

## Customizing Library Logging

To enable DEBUG logging for third-party libraries at TRACE level (-vvv), edit `paste_image_to_file_tool/logging_config.py`:

```python
# Configure dependent library loggers at TRACE level (-vvv)
if verbose_count >= 3:
    logging.getLogger("requests").setLevel(logging.DEBUG)
    logging.getLogger("urllib3").setLevel(logging.DEBUG)
    # Add your project-specific library loggers here
```
