:orphan:

Analysis workflow
=================

.. only:: html

   .. raw:: html

      <div class="tm-flow">
      <div class="route">
      <a href="prepare_data.html">
      <svg viewBox="0 0 90 54" aria-hidden="true">
      <rect x="5" y="4" width="54" height="45" rx="3" fill="currentColor" opacity=".09"/>
      <path d="M13 8v9m0 10v8m9-18v9m0 10v9" stroke="currentColor" stroke-width="6"/>
      <path d="M29 9v35m5-35v35m5-35v35m5-35v35m5-35v35m5-35v35" stroke="var(--tm-link)" stroke-width="3.4" stroke-dasharray="8 2 3 3 2 1"/>
      </svg>
      <strong>Start with SPM.mat</strong><span>Estimated first-level GLM with six head motion parameters (6 HMP) per session.</span></a>
      <a href="denoising_options.html">
      <svg viewBox="0 0 90 54" aria-hidden="true">
      <rect x="5" y="4" width="54" height="45" rx="3" fill="currentColor" opacity=".09"/>
      <path d="M13 8v9m0 10v8m9-18v9m0 10v9" stroke="currentColor" stroke-width="6"/>
      <path d="M29 9v35m5-35v35m5-35v35m5-35v35m5-35v35m5-35v35" stroke="var(--tm-link)" stroke-width="3.4" stroke-dasharray="8 2 3 3 2 1"/>
      <path d="M65 9v35m7-35v35m7-35v35" stroke="var(--tm-rust)" stroke-width="4" stroke-dasharray="3 2 8 3 2 1"/>
      </svg>
      <strong>Update the GLM</strong><span>Add the selected nuisance regressors and re-estimate the model.</span></a>
      <a href="DVARS.html#reading-the-qc-plots">
      <svg viewBox="0 0 90 54" aria-hidden="true" stroke-width="2" fill="none">
      <path d="M55 7h29v38H55zM61 16h17M61 22h17M61 28h12" stroke="currentColor"/>
      <path d="M3 4v42h44" stroke="currentColor" opacity=".5"/>
      <path d="M11 8l28 23M11 15l28 23M11 30l28-8M11 23l28 11" stroke="var(--tm-link)"/>
      <path d="M11 19l28 12" stroke="var(--tm-rust)" stroke-width="4"/>
      </svg>
      <strong>Review quality control</strong><span>With DVARS enabled, compare FD-DVARS correlations and save the report.</span></a>
      </div>
      <p class="introline">First time here? <a href="install.html">Install TMFC denoise</a> or <a href="overview.html">see the detailed overview</a>.</p>
      <div class="tm-steps">
      <div class="tm-step"><span>01</span><div><h3><a href="prepare_data.html">Check your inputs</a></h3><p>Prepare the SPM model and images for your analysis space.</p><div><a href="install.html">Installation</a><a href="overview.html">Overview</a><a href="select_subjects.html">Select subjects</a><a href="prepare_data.html">Data requirements</a></div></div></div>
      <div class="tm-step"><span>02</span><div><h3><a href="denoising_options.html">Choose a denoising strategy</a></h3><p>Review the motion model and select nuisance regressors.</p><div><a href="denoising_options.html">Options</a><a href="FD_plot.html">Head motion and FD</a><a href="spikereg.html">Spike regression</a></div></div></div>
      <div class="tm-step"><span>03</span><div><h3><a href="mask_generation.html">Prepare masks and tissue signals</a></h3><p>For tissue regressors or DVARS, check image selection and masks.</p><div><a href="select_anat.html">Structural images</a><a href="select_func.html">Functional images</a><a href="mask_generation.html">Masks</a><a href="physioreg.html">Regressors</a></div></div></div>
      <div class="tm-step"><span>04</span><div><h3><a href="model_estimation.html">Estimate the updated model</a></h3><p>Inspect the updated first-level GLM and its outputs.</p><div><a href="model_estimation.html">Model estimation</a><a href="overview.html#how-to-use-updated-glms">Using updated GLMs</a></div></div></div>
      <div class="tm-step"><span>05</span><div><h3><a href="DVARS.html">Review quality control</a></h3><p>Compare DVARS and FD–DVARS correlations before and after denoising.</p><div><a href="DVARS.html#reading-the-qc-plots">QC plots</a><a href="DVARS.html#example-report">Example report</a></div></div></div>
      </div>
      <div class="tm-help"><strong>Returning to an analysis?</strong><a href="overview.html#saving-and-loading-analysis-setups">Load a saved setup →</a><a href="FAQ.html">Browse the FAQ →</a></div>
      </div>
