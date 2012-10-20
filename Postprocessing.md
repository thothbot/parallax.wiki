# Post-processing

This is renderer plugin which is used to add additional effects.

To use Post-processing you need do the following steps:
* Plugin initialization in the `AnimatedScene` instance:
    ```java
    /* skipped */
    @Override
    protected void onStart() {
        /* skipped */
        Postprocessing composer = new Postprocessing( getRenderer(), getScene() );
    }
    ```
* Setup RenderPass, which is needed to render current scene in the post-processor :
    ```java
    RenderPass renderModel = new RenderPass( getScene(), camera );
    composer.addPass( renderModel );
    ```
* Disable auto-cleaning in WebGL renderer:
    ```java
    getRenderer().setAutoClear(false);
    ```