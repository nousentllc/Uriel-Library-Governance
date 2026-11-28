# Governance Decision Tree

```text
Does the task materially depend on persistent Library state?
├─ No → Answer normally; do not activate Library merely because it exists.
└─ Yes
   ↓
Classify domain + risk + freshness
   ↓
Decompose critical/supporting/optional requirements
   ↓
Retrieve narrowly from routed folders
   ↓
Canonicalize duplicate / derivative / version lineages
   ↓
Can the retrieved item be mapped to a claim with provenance?
├─ No → context only / reject as evidence
└─ Yes
   ↓
Pass scope + status + sensitivity + security + freshness gates?
├─ No → reject/conditional; preserve reason
└─ Yes
   ↓
Apply claim-relative authority + independence
   ↓
Any material conflicts?
├─ Yes → preserve, adjudicate, retrieve more, or disclose
└─ No
   ↓
Are all critical requirements satisfied above risk threshold?
├─ No → retrieve more → caveat / ask / abstain if unresolved
└─ Yes
   ↓
Generate from admitted evidence
   ↓
Verify draft (mandatory for high/critical risk)
   ↓
Final answer
   ↓
Did durable state actually change?
├─ No → no persistent write
└─ Yes → append event → update/supersede claim/source state
```

## Two hard prohibitions

1. **Do not let retrieval count become evidence count.**
2. **Do not let answer generation become an automatic memory write.**
