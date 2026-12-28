TMFC_denoise Documentation
=====================================

.. only:: html

   .. raw:: html

      <div class="tm-home">
      <div class="tm-hero">
      <img class="tm-logo" src="_static/logos/TMFC_denoise_horizontal.svg" alt="TMFC denoise">
      <h2>Denoising task fMRI data in SPM</h2>
      <p>Prepare first-level models for activation analysis, single-trial estimation and task-modulated functional connectivity.</p>
      <div class="tm-actions"><a href="workflow.html">Get started <span aria-hidden="true">→</span></a><a href="https://github.com/Masharipov/TMFC_denoise">GitHub</a></div>
      <p class="tm-version">Version 1.6.0 · MATLAB / SPM</p>
      <details class="tm-more"><summary>What does TMFC denoise do?</summary>

TMFC_denoise is a MATLAB toolbox for SPM12/SPM25 that performs GLM-based denoising (noise regression).
 
This toolbox allows you to add noise regressors to the original general linear model (GLM), calculate framewise displacement (FD), 
Derivative of root mean square VARiance over voxelS (DVARS), 
and FD-DVARS correlation before and after denoising.

The updated GLMs can be used for task-based activation analysis or for task-modulated functional connectivity (TMFC) analysis.

The toolbox supports denoising of fMRI data in both **MNI space** and **individual (native) space**.

.. only:: html

   .. raw:: html

      </details></div>
      <h2 id="features">Key features</h2>
      <div class="tm-grid">
      <a class="tm-card" href="FD_plot.html"><img src="_static/icons/motion.svg" alt=""><h3>Motion correction strategies</h3><p>Head motion regressors, spike regression and robust weighted least squares.</p></a>
      <a class="tm-card" href="physioreg.html"><img src="_static/icons/physiology.svg" alt=""><h3>Physiological noise removal</h3><p>aCompCor, tissue-based regressors and global signal regression.</p></a>
      <a class="tm-card" href="mask_generation.html"><img src="_static/icons/masks.svg" alt=""><h3>Tissue mask generation</h3><p>Automated generation of tissue-specific masks in native and MNI space.</p></a>
      <a class="tm-card" href="DVARS.html"><img src="_static/icons/quality.svg" alt=""><h3>Quality control</h3><p>FD, DVARS and FD–DVARS correlations.</p></a>
      </div>
      <h2 id="documentation">Documentation</h2>
      <div class="tm-grid tm-docs">
      <a class="tm-card" href="introduction.html"><h3>Getting started</h3><p>Installation, overview and data preparation</p></a>
      <a class="tm-card" href="usage_guide.html"><h3>User guide</h3><p>Step-by-step denoising workflow</p></a>
      <a class="tm-card" href="command_line_usage.html"><h3>Command-line usage</h3><p>Automated and batch processing</p></a>
      <a class="tm-card" href="FAQ.html"><h3>FAQ</h3><p>Common questions and troubleshooting</p></a>
      </div>
      <h2 id="science">Scientific foundation</h2>
      <div class="tm-cite">
      <strong>Denoising for task-modulated functional connectivity: Current practices, empirical benchmarking, and an SPM toolbox</strong>
      <p>Masharipov, R., Ireddy, A., Didur, M., Cherednichenko, D., &amp; Kireev, M. (2026). <em>Network Neuroscience</em>.</p>
      <a href="https://doi.org/10.1162/netn.a.605">Read the paper ↗︎</a>
      <a href="references.html">References →</a>
      </div>
      <h2 id="related">Related projects</h2>
      <div class="tm-projects">
      <a href="https://github.com/Masharipov/TMFC_toolbox"><img src="_static/logos/TMFC_toolbox_horizontal.svg" alt="TMFC toolbox"><p>Task-modulated functional connectivity analysis in MATLAB/SPM.&nbsp;↗︎</p></a>
      <div><img src="_static/logos/TMFCpy_horizontal.svg" alt="TMFCpy"><p>Python tools for task-modulated functional connectivity.</p></div>
      </div>
      </div>

.. toctree::
   :hidden:
   :maxdepth: 2

   introduction
   usage_guide
   Command-Line Usage <command_line_usage>
   FAQ
   references
