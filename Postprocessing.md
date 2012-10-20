# Post-processing

This is renderer plugin which is used to add additional rendering effects.

## How to use

To use Post-processing you should do the following:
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
* Add interesting post-processor pass/es:
    ```java
    BloomPass effectBloom = new BloomPass( 1.3 );
    ShaderPass effectCopy = new ShaderPass( new CopyShader() );
    effectCopy.setRenderToScreen(true);

    composer.addPass( effectBloom );
    composer.addPass( effectCopy );
    ```

## Available passes

## Shader pass