from app import cache
from functools import wraps

def cache_key(*args, **kwargs):
    """Generate cache key from arguments"""
    key_parts = [str(arg) for arg in args]
    key_parts.extend([f"{k}:{v}" for k, v in sorted(kwargs.items())])
    return ':'.join(key_parts)

def cached(timeout=300, key_prefix='view'):
    """Cache decorator"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            cache_key_value = f"{key_prefix}:{cache_key(*args, **kwargs)}"
            cached_result = cache.get(cache_key_value)
            
            if cached_result is not None:
                return cached_result
            
            result = f(*args, **kwargs)
            cache.set(cache_key_value, result, timeout=timeout)
            return result
        
        return decorated_function
    return decorator

def clear_cache(key_prefix):
    """Clear cache by prefix"""
    # Note: This is a simple implementation
    # For production, use cache.delete_memoized or similar
    cache.clear()