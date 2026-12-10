package main

import (
	"context"
	"errors"
	"fmt"
	"sync"
	"time"
)

// Fetcher pulls a page and reports how long it took.
type Fetcher interface {
	Fetch(ctx context.Context, url string) (Result, error)
}

type Result struct {
	URL      string
	Status   int
	Duration time.Duration
}

var ErrTimeout = errors.New("request timed out")

type fakeFetcher struct {
	delay time.Duration
}

func (f fakeFetcher) Fetch(ctx context.Context, url string) (Result, error) {
	start := time.Now()
	select {
	case <-time.After(f.delay):
		return Result{URL: url, Status: 200, Duration: time.Since(start)}, nil
	case <-ctx.Done():
		return Result{}, fmt.Errorf("%s: %w", url, ErrTimeout)
	}
}

func crawl(ctx context.Context, f Fetcher, urls []string) []Result {
	var (
		wg      sync.WaitGroup
		mu      sync.Mutex
		results = make([]Result, 0, len(urls))
	)

	for _, u := range urls {
		wg.Add(1)
		go func(url string) {
			defer wg.Done()
			res, err := f.Fetch(ctx, url)
			if err != nil {
				fmt.Println("error:", err)
				return
			}
			mu.Lock()
			results = append(results, res)
			mu.Unlock()
		}(u)
	}

	wg.Wait()
	return results
}

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), 250*time.Millisecond)
	defer cancel()

	urls := []string{"https://example.com", "https://example.org", "https://example.net"}
	for _, r := range crawl(ctx, fakeFetcher{delay: 100 * time.Millisecond}, urls) {
		fmt.Printf("%-24s %d in %v\n", r.URL, r.Status, r.Duration.Round(time.Millisecond))
	}
}
