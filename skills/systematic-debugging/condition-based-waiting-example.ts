// Generic synchronous reader: only undefined means "not ready".
// Prefer the project's native wait utilities when available.
export async function waitFor<T>(
  read: () => T | undefined,
  options: { timeoutMs: number; intervalMs: number; signal?: AbortSignal }
): Promise<T> {
  const { timeoutMs, intervalMs, signal } = options;
  if (!Number.isFinite(timeoutMs) || timeoutMs <= 0 ||
      !Number.isFinite(intervalMs) || intervalMs <= 0) {
    throw new RangeError("Invalid wait bounds");
  }
  const deadline = performance.now() + timeoutMs;
  const check = () => {
    if (signal?.aborted) throw new Error("Wait cancelled");
    if (performance.now() >= deadline) throw new Error("Condition timeout");
  };
  for (;;) {
    check();
    const result = read();
    check();
    if (result !== undefined) return result;
    const remaining = deadline - performance.now();
    if (remaining <= 0) throw new Error("Condition timeout");
    await new Promise<void>((resolve, reject) => {
      const cleanup = () => signal?.removeEventListener("abort", abort);
      const timer = setTimeout(() => { cleanup(); resolve(); },
        Math.min(intervalMs, remaining, 2_147_483_647));
      const abort = () => {
        clearTimeout(timer);
        cleanup();
        reject(new Error("Wait cancelled"));
      };
      signal?.addEventListener("abort", abort, { once: true });
      if (signal?.aborted) abort();
    });
  }
}
