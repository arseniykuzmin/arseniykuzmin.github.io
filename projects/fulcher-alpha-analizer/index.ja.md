---
subtitle: Fulcher-αスペクトルからH₂とD₂の回転温度と振動温度を求める公開Pythonパッケージ。
hero_caption: >
  パッケージの例題にある7本の測定線が7つの点になり、低温成分と高温成分を持つフィットから水素分子の2つの温度が得られます。
period: 2022–現在
links:
  - label: GitHub
    url: https://github.com/queezz/fulcheranalyzer
  - label: Zenodo DOI
    url: https://doi.org/10.5281/zenodo.21372075
films:
  fulcher-reel:
    licence: cc-by-4.0
    src: /projects/hydrogen-molecule-spectroscopy/fulcher-reel.mp4
    poster: /projects/hydrogen-molecule-spectroscopy/fulcher-reel.webp
    wide:
      src: /projects/hydrogen-molecule-spectroscopy/fulcher-reel-wide.mp4
      poster: /projects/hydrogen-molecule-spectroscopy/fulcher-reel-wide.webp
    alt: >
      2つの陽子と電子の雲で描いた水素分子が回転し、伸び縮みする動画。電子が1つに衝突し、その分子が赤い光子を成長するスペクトルへ送る。最後に線がボルツマンプロットになり、冷たい温度と熱い温度が現れる。
    caption: >
      LHDの公表データ：放電152478のフレーム10のスペクトル（JQSRT 2021）と、訂正後の2温度フィット（2022）、いずれもd状態。分子は簡単なモデルで描いています。光子の数は公表されたフィットに従い、背後の測定スペクトルがその検証になっています。
gallery:
  - src: /projects/fulcher-alpha-analizer/fulcher-spectra-lhd.png
    caption: >
      LHDの水素プラズマと重水素プラズマのFulcher-αスペクトル。印は解析に使った線を示します。JQSRT 2021の図5のデータです。
  - src: /projects/fulcher-alpha-analizer/boltzmann-h2-lhd.png
    caption: >
      これらの線から求めたH₂の占有密度と、公表済みの2温度フィット（2022年の正誤表）。これは励起状態の温度で、基底状態の分子ではおよそ2倍になります。
  - src: /projects/fulcher-alpha-analizer/boltzmann-d2-lhd.png
    caption: >
      D₂についても同様です。4つの振動準位の線を使っています。
---
プラズマ中の水素分子は、Fulcher-α帯と呼ばれる赤い線の帯を発します。これらの線の明るさから、分子がどれだけ熱いかがわかります。このパッケージはその解析を行います。Q枝の線強度からボルツマンプロットを作り、1温度と2温度の分布をフィットし、コロナモデルを使って励起（d）電子状態と基底（X）電子状態の両方の温度を求めます。

<!--more-->

## できること

- 水素と重水素の回転準位の占有密度をボルツマンプロットでフィットします。温度は1つでも2つでも扱えます。
- コロナモデルで、励起状態の占有密度を基底状態の分布に換算します。
- 公表されたアインシュタイン係数の表から選べます。報告された不確かさを伴う、推奨の半経験的なデータセットも含まれています。
- バッチコマンドで、抽出した線強度のデータセット全体を処理し、要約表と品質確認用のプロットを書き出します。必要なら並列で実行します。

下の動画は、このパッケージがフィットしている物理を示しています。電子衝突は水素分子の回転を変えずにd状態へ励起するので、Fulcher-α帯のQ枝の各線は1つの回転準位にある分子を数えることになり、その数のボルツマンプロットは冷たい成分と熱い成分に分かれます。

[[fulcher-reel]]

## 再現性を前提にした設計

テストスイートは、公表したLHDの結果（H₂とD₂の回転振動準位の占有密度についての2021年のJQSRT論文）の背後にある解析をすべてやり直し、得られた数値を公表値と照合します。物理定数、式、データファイルのどれかがうっかり変わると、テストは失敗します。リリースしたバージョンはDOI付きでZenodoに保管しているので、論文では、使ったコードそのものを正確に引用できます。
