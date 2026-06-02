# library visualization data
import plotly.express as px
import plotly.graph_objects as go


# function get timeseries plot
def timeseries(df, title):

    # create a plot
    fig = go.Figure()

    # add lineplot with graph object
    for column in df.columns[1:]:
        fig.add_trace(go.Scatter(x=df["Date"], y=df[column], mode="lines", name=column))

    # add colors on lineplot
    colorscale = px.colors.diverging.Portland_r
    # colorscale = px.colors.qualitative.G10
    for i, trace in enumerate(fig.data):
        trace.update(line=dict(color=colorscale[i]))

    # update layout lineplot
    fig.update_layout(
        title="Visualization of " + str(title),
        xaxis_title="",
        yaxis_title="",
        legend=dict(
            title="", orientation="h", yanchor="top", y=1.1, xanchor="center", x=0.5
        ),
    )

    # return values
    return fig
