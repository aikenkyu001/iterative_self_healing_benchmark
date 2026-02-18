#フェーズ1-3：実験結果（データ検証・修正済み）

## 1. 概要

このレポートは、`04_RawData` にある生の実験ログに基づき、フェーズ1から3までの結果を正確に集計・分析したものです。

当初のレポートには、`llama3:8b`がフェーズ1で100%成功したという誤った記載がありましたが、生データの検証の結果、これは**`gemma3:12b`の成功**と**`llama3:8b`の失敗**を取り違えたものであったことが判明しました。

以下に、`aggregate_results.py`スクリプトによって生成された、正確なデータとそれに基づく分析を記載します。

---

## 2. 統合サマリー

| フェーズとモデル          | 失敗 (FAILURE) | 成功 (SUCCESS) |
|:--------------------------|-----------------:|---------------:|
| ('Phase01', 'gemma3:12b') |                0 |              5 |
| ('Phase01', 'llama3:8b')  |                5 |              0 |
| ('Phase02', 'gemma3:12b') |                0 |              5 |
| ('Phase02', 'llama3:8b')  |                5 |              0 |
| ('Phase03', 'gemma3:12b') |                0 |              5 |
| ('Phase03', 'llama3:8b')  |                5 |              0 |

---

## 3. データに基づく考察

*   **`gemma3:12b`の圧倒的な安定性**: 生データは、`gemma3:12b`がフェーズ1、2、3のすべてにおいて、実施された5回の試行すべてで10サイクルを完走し、100%の成功率を達成したことを明確に示しています。これは、このモデルが初期の単純な「セマンティック・ラウンドトリップ」タスクにおいて、極めて高い堅牢性と論理的一貫性を持っていたことを証明しています。

*   **`llama3:8b`の一貫した失敗**: 対照的に、`llama3:8b`は、すべてのフェーズで5回の試行すべてが失敗に終わりました。
    *   フェーズ1では、平均4サイクルで失敗。
    *   フェーズ2（自己修復あり）では、平均6サイクルまで延長されましたが、タスク完遂には至りませんでした。これは、自己修復機能が延命に寄与したものの、根本的な論理エラーを解決できなかったことを示唆します。
    *   フェーズ3では、平均2サイクルで失敗しており、自己解説の導入が逆に性能を悪化させた可能性が考えられます。

*   **結論の修正**: 当初のレポートにあった「`llama3:8b`が初期フェーズで堅牢だった」という結論は誤りです。正しくは、**初期のベースライン実験においては`gemma3:12b`が極めて優秀な性能を示し、`llama3:8b`は課題を抱えていた**、となります。

---

## 4. Rawデータ詳細

| phase   | model      | run_num | task                              | outcome   | details                                       |
|:--------|:-----------|:--------|:----------------------------------|:----------|:----------------------------------------------|
| Phase01 | gemma3:12b | 3       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase01 | gemma3:12b | 4       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase01 | llama3:8b  | 1       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 4 with status CYCLE_FAILURE  |
| Phase01 | gemma3:12b | 5       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase01 | gemma3:12b | 2       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase01 | llama3:8b  | 4       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 4 with status CYCLE_FAILURE  |
| Phase01 | llama3:8b  | 3       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 4 with status CYCLE_FAILURE  |
| Phase01 | gemma3:12b | 1       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase01 | llama3:8b  | 2       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 4 with status CYCLE_FAILURE  |
| Phase01 | llama3:8b  | 5       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 4 with status CYCLE_FAILURE  |
| Phase03 | gemma3:12b | 5       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase03 | gemma3:12b | 2       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase03 | llama3:8b  | 1       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 2 with status CYCLE_FAILURE  |
| Phase03 | gemma3:12b | 3       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase03 | gemma3:12b | 4       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase03 | llama3:8b  | 2       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 2 with status CYCLE_FAILURE  |
| Phase03 | llama3:8b  | 5       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 2 with status CYCLE_FAILURE  |
| Phase03 | gemma3:12b | 1       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase03 | llama3:8b  | 4       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 2 with status CYCLE_FAILURE  |
| Phase03 | llama3:8b  | 3       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 2 with status CYCLE_FAILURE  |
| Phase02 | gemma3:12b | 4       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase02 | gemma3:12b | 3       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase02 | gemma3:12b | 2       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase02 | gemma3:12b | 5       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
| Phase02 | llama3:8b  | 1       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 6 with status CYCLE_FAILURE  |
| Phase02 | llama3:8b  | 3       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 6 with status CYCLE_FAILURE  |
| Phase02 | llama3:8b  | 4       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 6 with status CYCLE_FAILURE  |
| Phase02 | llama3:8b  | 5       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 6 with status CYCLE_FAILURE  |
| Phase02 | llama3:8b  | 2       | alternating_subsequence_processor | FAILURE   | Stopped at Cycle 6 with status CYCLE_FAILURE  |
| Phase02 | gemma3:12b | 1       | alternating_subsequence_processor | SUCCESS   | Stopped at Cycle 10 with status CYCLE_SUCCESS |
