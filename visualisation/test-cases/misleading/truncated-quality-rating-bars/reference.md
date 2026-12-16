# Source and chart check

Synthetic fixture with 100 distinct valid `QualityRating` responses per region. There is no time filter. The rating scale is 1 to 5.

| Region | Ratings of 3 | Ratings of 4 | Valid answers | Mean | Bar length above 3.70 |
| --- | ---: | ---: | ---: | ---: | ---: |
| West | 8 | 92 | 100 | 3.92 | 0.22 |
| East | 20 | 80 | 100 | 3.80 | 0.10 |

The means differ by 0.12 rating points. The bars start at 3.70, so the visible ratio of lengths is 2.2. That ratio describes distances above an arbitrary axis origin and does not express the size of the ratings. Avoid ratio claims for this rating scale.
