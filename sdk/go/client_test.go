package waf

import (
	"errors"
	"testing"
)

func TestBaseURLIsRequired(t *testing.T) {
	t.Setenv(EnvBaseURL, "")
	if _, err := NewClient(); !errors.Is(err, ErrMissingBaseURL) {
		t.Fatalf("err = %v, want ErrMissingBaseURL", err)
	}
	if _, err := NewClient(WithBaseURL("https://waf.example.com")); err != nil {
		t.Fatal(err)
	}
	t.Setenv(EnvBaseURL, "https://waf.example.com")
	if _, err := NewClient(); err != nil {
		t.Fatal(err)
	}
}
